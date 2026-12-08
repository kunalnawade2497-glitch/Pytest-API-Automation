
import pytest

from utils.data_reader import read_json
from utils.response_validator import ResponseValidator


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.booking
def test_create_booking(authenticated_booking_api):

    # Read booking data from JSON file
    booking_data = read_json("booking_data.json")["valid_booking"]

    # Send POST request
    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    # Validate response status
    ResponseValidator.validate_status_code(response, 200)

    response_data = response.json()

    # Validate booking ID
    assert "bookingid" in response_data
    booking_id = response_data["bookingid"]

    # Validate created booking details
    created_booking = response_data["booking"]

    assert created_booking["firstname"] == booking_data["firstname"]
    assert created_booking["lastname"] == booking_data["lastname"]
    assert created_booking["totalprice"] == booking_data["totalprice"]
    assert created_booking["depositpaid"] == booking_data["depositpaid"]

    print("Created Booking ID:", booking_id)
    print("Created Booking:", created_booking)

    # Cleanup: Delete the created booking
    delete_response = authenticated_booking_api.delete_booking(
        booking_id,
        timeout=30
    )

    assert delete_response.status_code == 201

    print("Booking deleted successfully")
