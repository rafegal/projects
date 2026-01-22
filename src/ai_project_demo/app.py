from datetime import date, timedelta

import pandas as pd
import plotly.express as px
import streamlit as st

from ai_project_demo.api_client import api_client
from ai_project_demo.config import BASE_URL
from ai_project_demo.constants import EXECUTION_STATUS_CHOICES
from ai_project_demo.database import execute_query

st.set_page_config(
    page_title="AI Project Demo",
    page_icon="📊",
    layout="wide",
)

st.title("AI Project Demo")
st.write("Dashboard de Tickets por Automação")

st.sidebar.header("Filtros")

today = date.today()
default_start = today - timedelta(days=30)

col1, col2 = st.sidebar.columns(2)
with col1:
    start_date = st.date_input("Data Inicial", value=default_start)
with col2:
    end_date = st.date_input("Data Final", value=today)

if start_date > end_date:
    st.error("Data inicial não pode ser maior que a data final.")
    st.stop()

status_options = list(EXECUTION_STATUS_CHOICES.values())
selected_statuses = st.sidebar.multiselect(
    "Filtrar por Status",
    options=status_options,
    default=[],
    placeholder="Todos os status",
)

selected_status_codes = [
    code for code, label in EXECUTION_STATUS_CHOICES.items() if label in selected_statuses
]


@st.cache_data(ttl=300)
def get_tickets_by_schedule(start: date, end: date) -> pd.DataFrame:
    query = """
        SELECT
            s.name AS schedule_name,
            COUNT(t.id) AS ticket_count
        FROM ticket t
        INNER JOIN schedule s ON t.schedule_id = s.id
        WHERE t.created_date_ticket >= %s
          AND t.created_date_ticket < %s
        GROUP BY s.name
        ORDER BY ticket_count DESC
    """
    end_plus_one = end + timedelta(days=1)
    results = execute_query(query, (start, end_plus_one))
    return pd.DataFrame(results)


@st.cache_data(ttl=300)
def get_tickets_list(
    start: date, end: date, base_url: str, status_codes: list[str] | None = None
) -> pd.DataFrame:
    base_query = f"""
        SELECT
            '{base_url}/task_engine/ticket/' + CAST(t.id AS VARCHAR) AS url,
            t.id,
            CASE t.execution_status
                WHEN 'PE' THEN 'Pending'
                WHEN 'PR' THEN 'Processing'
                WHEN 'SC' THEN 'Success'
                WHEN 'ER' THEN 'Error'
                WHEN 'QU' THEN 'Queue'
                WHEN 'RT' THEN 'Queue (Retry)'
                WHEN 'CT' THEN 'Creating tickets'
                WHEN 'CA' THEN 'Canceled'
                ELSE t.execution_status
            END AS status,
            t.created_date_ticket,
            te.name AS team_name
        FROM ticket t
        INNER JOIN schedule s ON t.schedule_id = s.id
        INNER JOIN team te ON s.team_id = te.id
        WHERE t.created_date_ticket >= %s
          AND t.created_date_ticket < %s
    """
    end_plus_one = end + timedelta(days=1)
    params: list = [start, end_plus_one]

    if status_codes:
        placeholders = ", ".join(["%s"] * len(status_codes))
        base_query += f" AND t.execution_status IN ({placeholders})"
        params.extend(status_codes)

    base_query += " ORDER BY t.created_date_ticket DESC"

    results = execute_query(base_query, tuple(params))
    return pd.DataFrame(results)


df = get_tickets_by_schedule(start_date, end_date)

if df.empty:
    st.warning("Nenhum ticket encontrado no período selecionado.")
else:
    st.subheader(f"Tickets por Automação ({start_date} a {end_date})")

    total_tickets = df["ticket_count"].sum()
    st.metric("Total de Tickets", f"{total_tickets:,}")

    fig = px.pie(
        df,
        names="schedule_name",
        values="ticket_count",
        title="Distribuição de Tickets por Automação",
        hole=0.3,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(showlegend=True, legend_title="Automação")

    st.plotly_chart(fig, use_container_width=True)

    with st.expander("Ver dados em tabela"):
        st.dataframe(
            df.rename(
                columns={"schedule_name": "Automação", "ticket_count": "Quantidade"}
            ),
            use_container_width=True,
        )

st.divider()
st.subheader("Listagem de Tickets")

df_tickets = get_tickets_list(
    start_date,
    end_date,
    BASE_URL,
    selected_status_codes if selected_status_codes else None,
)

if df_tickets.empty:
    st.info("Nenhum ticket encontrado com os filtros selecionados.")
else:
    st.write(f"Total: {len(df_tickets):,} tickets")

    df_display = df_tickets.copy()
    df_display["reprocess"] = False

    edited_df = st.data_editor(
        df_display,
        column_config={
            "url": st.column_config.LinkColumn("ID", display_text=r"(\d+)$"),
            "id": None,
            "status": st.column_config.TextColumn("Status"),
            "created_date_ticket": st.column_config.DatetimeColumn(
                "Data de Criação", format="YYYY-MM-DD HH:mm:ss"
            ),
            "team_name": st.column_config.TextColumn("Time"),
            "reprocess": st.column_config.CheckboxColumn("Reprocessar"),
        },
        disabled=["url", "id", "status", "created_date_ticket", "team_name"],
        hide_index=True,
        use_container_width=True,
    )

    selected_tickets = edited_df[edited_df["reprocess"]]["id"].tolist()

    if selected_tickets:
        st.write(f"Tickets selecionados: {len(selected_tickets)}")

        @st.dialog("Confirmar Reprocessamento")
        def confirm_reprocess():
            st.write(f"Deseja reprocessar {len(selected_tickets)} ticket(s)?")
            st.write(f"IDs: {', '.join(map(str, selected_tickets))}")

            col1, col2 = st.columns(2)
            with col1:
                if st.button("Confirmar", type="primary", use_container_width=True):
                    with st.spinner("Reprocessando..."):
                        success = 0
                        errors = []
                        for ticket_id in selected_tickets:
                            try:
                                api_client.reprocess_ticket(ticket_id)
                                success += 1
                            except Exception as e:
                                errors.append(f"Ticket {ticket_id}: {e}")

                        if success > 0:
                            st.success(f"{success} ticket(s) reprocessado(s)!")
                        if errors:
                            for error in errors:
                                st.error(error)

                        st.cache_data.clear()
            with col2:
                if st.button("Cancelar", use_container_width=True):
                    st.rerun()

        if st.button("Reprocessar Selecionados", type="primary"):
            confirm_reprocess()
