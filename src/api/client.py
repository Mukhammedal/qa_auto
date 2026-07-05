import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()


class ReqResClient:
    def __init__(self, base_url: str | None = None, api_key: str | None = None, timeout: int = 10):
        self.base_url = (base_url or os.getenv("REQRES_BASE_URL") or "https://reqres.in").rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})
        key = api_key if api_key is not None else os.getenv("REQRES_API_KEY")
        if key:
            self.session.headers.update({"x-api-key": key})

    def _request(self, method: str, path: str, **kwargs: Any) -> requests.Response:
        url = f"{self.base_url}{path}"
        return self.session.request(method=method, url=url, timeout=self.timeout, **kwargs)

    def get_users(self, page: int = 2) -> requests.Response:
        return self._request("GET", "/api/users", params={"page": page})

    def get_user(self, user_id: int) -> requests.Response:
        return self._request("GET", f"/api/users/{user_id}")

    def create_user(self, payload: dict[str, Any]) -> requests.Response:
        return self._request("POST", "/api/users", json=payload)

    def update_user(self, user_id: int, payload: dict[str, Any]) -> requests.Response:
        return self._request("PUT", f"/api/users/{user_id}", json=payload)

    def delete_user(self, user_id: int) -> requests.Response:
        return self._request("DELETE", f"/api/users/{user_id}")

    def login(self, payload: dict[str, Any]) -> requests.Response:
        return self._request("POST", "/api/login", json=payload)
