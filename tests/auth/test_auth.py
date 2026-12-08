
import pytest
from api.auth_api import AuthAPI


@pytest.mark.auth
@pytest.mark.regression
def test_authentication_with_invalid_credentials():

    auth_api = AuthAPI()

    try:
        response = auth_api.create_token(
            "invalid_user",
            "invalid_password",
            timeout=30
        )

        print("Status Code:", response.status_code)
        print("Response:", response.json())

        assert response.status_code == 200
        assert response.json().get("reason") == "Bad credentials"
        assert "token" not in response.json()

    finally:
        auth_api.close()
