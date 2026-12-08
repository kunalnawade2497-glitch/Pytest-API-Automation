
import pytest
from api.booking_api import BookingAPI
from api.auth_api import AuthAPI
from config.settings import USERNAME, PASSWORD

@pytest.fixture
def booking_api():

    api = BookingAPI()

    yield api

    api.close()


@pytest.fixture
def authenticated_booking_api():

    auth_api = AuthAPI()
    booking_api = BookingAPI()

    try:
        # Generate authentication token
        auth_response = auth_api.create_token(
            USERNAME,
            PASSWORD,
            timeout=30
        )

        assert auth_response.status_code == 200

        token = auth_response.json()["token"]

        # Set authentication cookie
        booking_api.set_auth_token(token)

        yield booking_api

    finally:
        auth_api.close()
        booking_api.close()
