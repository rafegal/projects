import httpx

from ai_project_demo.config import API_PASSWORD, API_USERNAME, BASE_URL


class APIClient:
    def __init__(self):
        self.base_url = BASE_URL
        self._access_token: str | None = None

    def _get_token(self) -> str:
        if self._access_token:
            return self._access_token

        response = httpx.post(
            f"{self.base_url}/internal/api/v1/auth/token/pair",
            json={"username": API_USERNAME, "password": API_PASSWORD},
        )
        response.raise_for_status()
        data = response.json()
        self._access_token = data["access"]
        return self._access_token

    def _get_headers(self) -> dict:
        return {"Authorization": f"Bearer {self._get_token()}"}

    def reprocess_ticket(self, ticket_id: int) -> dict:
        response = httpx.post(
            f"{self.base_url}/internal/api/v1/tickets/{ticket_id}/reprocess",
            headers=self._get_headers(),
            json={},
        )
        response.raise_for_status()
        return response.json()


api_client = APIClient()
