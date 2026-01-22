import pymssql
from contextlib import contextmanager

from ai_project_demo.config import DB_SERVER, DB_DATABASE, DB_USER, DB_PASSWORD


@contextmanager
def get_connection():
    conn = pymssql.connect(
        server=DB_SERVER,
        database=DB_DATABASE,
        user=DB_USER,
        password=DB_PASSWORD,
    )
    try:
        yield conn
    finally:
        conn.close()


def execute_query(query: str, params: tuple | None = None) -> list[dict]:
    with get_connection() as conn:
        cursor = conn.cursor(as_dict=True)
        cursor.execute(query, params)
        return cursor.fetchall()
