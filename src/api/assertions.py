from requests import Response


def assert_status_code(response: Response, expected_status: int) -> None:
    assert response.status_code == expected_status, (
        f"Expected status {expected_status}, got {response.status_code}. Body: {response.text}"
    )


def assert_pagination_structure(body: dict) -> None:
    required_fields = {"page", "per_page", "total", "total_pages", "data"}
    assert required_fields.issubset(body.keys())
    assert isinstance(body["data"], list)
    assert isinstance(body["page"], int)
    assert isinstance(body["per_page"], int)
    assert isinstance(body["total"], int)
    assert isinstance(body["total_pages"], int)


def assert_user_structure(user: dict) -> None:
    required_fields = {"id", "email", "first_name", "last_name", "avatar"}
    assert required_fields.issubset(user.keys())
