
import pytest

from api.booking_api import BookingAPI
from api.auth_api import AuthAPI
from config.settings import USERNAME, PASSWORD
from utils.logger import get_logger


logger = get_logger("TestExecution")


# --------------------------------------------------
# Automatic Test Execution Logging
# --------------------------------------------------

@pytest.fixture(autouse=True)
def log_test_execution(request):

    logger.info("STARTED TEST: %s", request.node.nodeid)

    yield

    logger.info("FINISHED TEST: %s", request.node.nodeid)


# --------------------------------------------------
# Booking API Fixture
# --------------------------------------------------

@pytest.fixture(scope="function")
def booking_api():

    api = BookingAPI()

    yield api

    api.close()


# --------------------------------------------------
# Authenticated Booking API Fixture
# --------------------------------------------------

@pytest.fixture(scope="function")
def authenticated_booking_api(booking_api):

    auth_api = AuthAPI()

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
