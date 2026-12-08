
import pytest

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.smoke
def test_register_empty_body_returns_422_with_field_errors(api):
    """Goal: server-side validation.
    Expected: 422 and error lists for email and password."""
    response = api.post("/users/register", data={})

    assert response.status == 422, response.text()
    errors = response.json()
    assert "email" in errors and "password" in errors, errors


def test_register_response_does_not_expose_password(api):
    """Goal: verify registration response does not expose credentials."""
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
    """Goal: verify a registered user can log in and receive a bearer token."""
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
    """Goal: bearer token grants access to the user's own profile."""
    response = api.get("/users/me", headers=auth_headers)

    assert response.status == 200, response.text()
    assert response.json()["email"] == test_user["email"]
