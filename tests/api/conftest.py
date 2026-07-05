import pytest

from api.client import ReqResClient


@pytest.fixture(scope="session")
def reqres_client() -> ReqResClient:
    return ReqResClient()


@pytest.fixture
def valid_user_payload() -> dict[str, str]:
    return {"name": "Muhammedali", "job": "QA Automation Engineer"}
