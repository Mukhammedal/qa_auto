import allure
import pytest

from api.assertions import assert_pagination_structure, assert_status_code, assert_user_structure


@allure.epic("ReqRes API")
@allure.feature("Users")
@pytest.mark.api
class TestUsersApi:
    @allure.title("Get users list: happy path and pagination structure")
    def test_get_users_list_with_pagination(self, reqres_client):
        response = reqres_client.get_users(page=2)
        assert_status_code(response, 200)

        body = response.json()
        assert_pagination_structure(body)
        assert body["page"] == 2
        assert len(body["data"]) == body["per_page"]
        for user in body["data"]:
            assert_user_structure(user)

    @allure.title("Get existing user by ID")
    @pytest.mark.parametrize("user_id", [1, 2, 12])
    def test_get_existing_user_by_id(self, reqres_client, user_id):
        response = reqres_client.get_user(user_id)
        assert_status_code(response, 200)

        body = response.json()
        assert "data" in body
        assert body["data"]["id"] == user_id
        assert_user_structure(body["data"])

    @allure.title("Get non-existing user by ID returns 404")
    def test_get_non_existing_user_returns_404(self, reqres_client):
        response = reqres_client.get_user(23)
        assert_status_code(response, 404)
        assert response.json() == {}

    @allure.title("Create user: happy path")
    def test_create_user_success(self, reqres_client, valid_user_payload):
        response = reqres_client.create_user(valid_user_payload)
        assert_status_code(response, 201)

        body = response.json()
        assert body["name"] == valid_user_payload["name"]
        assert body["job"] == valid_user_payload["job"]
        assert "id" in body
        assert "createdAt" in body

    @allure.title("Create user: negative payload with empty name")
    def test_create_user_with_empty_name_is_handled(self, reqres_client):
        response = reqres_client.create_user({"name": "", "job": "QA"})
        # ReqRes is a fake API: it may still return 201. The test documents current behavior
        # and verifies that the response is stable and parseable.
        assert response.status_code in (201, 400)
        assert response.headers.get("content-type", "").startswith("application/json")

    @allure.title("Login with invalid data returns error")
    def test_login_with_invalid_data_returns_error(self, reqres_client):
        response = reqres_client.login({"email": "peter@klaven"})
        assert_status_code(response, 400)

        body = response.json()
        assert "error" in body

    @allure.title("Update user: happy path")
    def test_update_user_success(self, reqres_client):
        payload = {"name": "Ali", "job": "Senior QA"}
        response = reqres_client.update_user(2, payload)
        assert_status_code(response, 200)

        body = response.json()
        assert body["name"] == payload["name"]
        assert body["job"] == payload["job"]
        assert "updatedAt" in body
