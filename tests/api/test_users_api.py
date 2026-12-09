
import pytest

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.smoke
def test_register_empty_body_returns_422_with_field_errors(api):
    """Goal: verify that registration rejects a request with missing fields.
    Precondition: the registration endpoint is available and the request body is empty.
    Expected: HTTP 422 with error fields for email and password."""
    response = api.post("/users/register", data={})

    assert response.status == 422, response.text()
    errors = response.json()
    assert "email" in errors and "password" in errors, errors


def test_register_response_does_not_expose_password(api):
    """Goal: verify that the registration response omits the password.
    Precondition: an unused email and a valid registration payload are available.
    Expected: HTTP 201 with the submitted email and no password field."""
    from conftest import new_email, register_user, strong_password

    email = new_email()
    password = strong_password()

    response = register_user(api, email, password)

    assert response.status == 201, response.text()

    body = response.json()
    assert "password" not in body
    assert body.get("email") == email


@pytest.mark.smoke
def test_login_with_own_account_returns_bearer_token(api, test_user):
    """Goal: verify that a registered user receives a bearer token after login.
    Precondition: the test_user fixture has registered an account with known credentials.
    Expected: HTTP 200 with a non-empty access token and a bearer type if provided."""
    response = api.post(
        "/users/login",
        data={
            "email": test_user["email"],
            "password": test_user["password"],
        },
    )

    assert response.status == 200, response.text()

    body = response.json()
    assert body.get("access_token"), body
    assert body.get("token_type", "bearer").lower() == "bearer"


def test_users_me_with_token_returns_own_profile(api, auth_headers, test_user):
    """Goal: verify that the profile endpoint returns the authenticated user's account.
    Precondition: a registered test user has a valid bearer token.
    Expected: HTTP 200 with an email matching that user's registration."""
    response = api.get("/users/me", headers=auth_headers)

    assert response.status == 200, response.text()
    assert response.json()["email"] == test_user["email"]
