"""Клиент Petstore API. Тонкая обёртка над requests.Session."""

import requests
import random
import logging

logger = logging.getLogger(__name__)


class PetstoreAPIError(Exception):
    """Raised when Petstore API returns 4xx/5xx or unexpected response."""

    def __init__(
        self, message: str, status_code: int | None = None, body: dict | None = None
    ):
        super().__init__(message)
        self.status_code = status_code
        self.body = body


class PetstoreClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
            }
        )

    # ---------- helpers ----------

    @staticmethod
    def _safe_json(response: requests.Response) -> dict | None:
        """Body может быть не JSON (Petstore 404 отдаёт plain text). Не падаем."""
        try:
            return response.json()
        except ValueError:
            return {"text": response.text}

    def _raise_for_status(self, response: requests.Response, action: str) -> None:
        """Если 4xx/5xx — кидаем PetstoreAPIError с деталями."""
        if not response.ok:
            raise PetstoreAPIError(
                f"{action} failed with status {response.status_code}",
                status_code=response.status_code,
                body=self._safe_json(response),
            )

    # ---------- API ----------

    def create_pet(
        self, name: str, status: str = "available", pet_id: int | None = None
    ) -> dict:
        logger.info(f"POST /pet name={name!r} status={status!r}")
        payload = {
            "id": pet_id
            if pet_id is not None
            else random.randint(10_000_000, 99_999_999),
            "name": name,
            "photoUrls": [],
            "tags": [],
            "status": status,
        }
        response = self.session.post(f"{self.base_url}/pet", json=payload)
        logger.debug(f"Response {response.status_code}: {response.text[:200]}")
        self._raise_for_status(response, "POST /pet")
        return response.json()

    def get_pet(self, pet_id: int) -> dict:
        response = self.session.get(f"{self.base_url}/pet/{pet_id}")
        self._raise_for_status(response, f"GET /pet/{pet_id}")
        return response.json()

    def update_pet(
        self, pet_id: int, name: str | None = None, status: str | None = None
    ) -> dict:
        existing = self.get_pet(pet_id)
        if name is not None:
            existing["name"] = name
        if status is not None:
            existing["status"] = status
        response = self.session.put(f"{self.base_url}/pet", json=existing)
        self._raise_for_status(response, "PUT /pet")
        return response.json()

    def delete_pet(self, pet_id: int) -> None:
        response = self.session.delete(f"{self.base_url}/pet/{pet_id}")
        self._raise_for_status(response, f"DELETE /pet/{pet_id}")

    def find_by_status(self, status: str) -> list[dict]:
        response = self.session.get(
            f"{self.base_url}/pet/findByStatus", params={"status": status}
        )
        self._raise_for_status(response, f"GET /pet/findByStatus?status{status}")
        return response.json()
