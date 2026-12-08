
import pytest

from utils.response_validator import ResponseValidator


@pytest.mark.smoke
@pytest.mark.booking
def test_validate_booking_response(booking_api):

    # Get booking IDs
    response = booking_api.get_all_bookings(timeout=30)

    # Validate status code
    ResponseValidator.validate_status_code(response, 200)

    # Validate response header
    ResponseValidator.validate_header(response, "Content-Type")

    # Validate response body
    response_data = response.json()

    assert isinstance(response_data, list)
    assert len(response_data) > 0

    # Get first booking ID
    booking_id = response_data[0]["bookingid"]

    # Get booking details
    booking_response = booking_api.get_booking_by_id(
        booking_id,
        timeout=30
    )

    # Validate booking response
    ResponseValidator.validate_status_code(booking_response, 200)

    ResponseValidator.validate_json_key(
        booking_response,
        "firstname"
    )

    ResponseValidator.validate_data_type(
        booking_response,
        "firstname",
        str
    )

    ResponseValidator.validate_data_type(
        booking_response,
        "totalprice",
        int
    )

    ResponseValidator.validate_data_type(
        booking_response,
        "depositpaid",
        bool
    )

    ResponseValidator.validate_response_time(
        booking_response,
        10
    )

    print("Booking ID:", booking_id)
    print("Response:", booking_response.json())
