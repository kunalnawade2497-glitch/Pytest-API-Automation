
import pytest

from utils.data_reader import read_json
from utils.response_validator import ResponseValidator


@pytest.mark.regression
@pytest.mark.booking
def test_delete_booking(authenticated_booking_api):

    # Step 1: Read booking data
    booking_data = read_json("booking_data.json")["valid_booking"]

    # Step 2: Create a booking
    create_response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    ResponseValidator.validate_status_code(create_response, 200)

    booking_id = create_response.json()["bookingid"]

    print("Created Booking ID:", booking_id)

    # Step 3: Delete the booking
    delete_response = authenticated_booking_api.delete_booking(
        booking_id,
        timeout=30
    )

    assert delete_response.status_code == 201

    print("Booking deleted successfully")

    # Step 4: Verify the booking no longer exists
    get_response = authenticated_booking_api.get_booking_by_id(
        booking_id,
        timeout=30
    )

    ResponseValidator.validate_status_code(get_response, 404)

    print("Verified: Booking no longer exists")
