
from api.auth_api import AuthAPI
from config.settings import USERNAME, PASSWORD


def test_generate_auth_token():

    auth_api = AuthAPI()

    try:
        response = auth_api.create_token(
            USERNAME,
            PASSWORD,
            timeout=30
        )

        print("Status Code:", response.status_code)
        print("Authentication Response:", response.json())

        assert response.status_code == 200

        response_data = response.json()

        assert "token" in response_data
        assert isinstance(response_data["token"], str)
        assert len(response_data["token"]) > 0

    finally:
        auth_api.close()
