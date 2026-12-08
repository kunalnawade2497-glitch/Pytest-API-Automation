
import pytest

from utils.response_validator import ResponseValidator


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.booking
def test_get_all_bookings(booking_api):

    response = booking_api.get_all_bookings(timeout=30)

    ResponseValidator.validate_status_code(response, 200)

    booking_ids = response.json()

    assert isinstance(booking_ids, list)
    assert len(booking_ids) > 0

    print("Total Bookings:", len(booking_ids))
    print("First Booking ID:", booking_ids[0]["bookingid"])


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.booking
def test_get_booking_by_id(booking_api):

    # First, get all booking IDs
    response = booking_api.get_all_bookings(timeout=30)

    ResponseValidator.validate_status_code(response, 200)

    booking_ids = response.json()
    assert len(booking_ids) > 0

    # Get the first booking ID
    booking_id = booking_ids[0]["bookingid"]

    # Retrieve booking details
    booking_response = booking_api.get_booking_by_id(
        booking_id,
        timeout=30
    )

    ResponseValidator.validate_status_code(booking_response, 200)

    booking_data = booking_response.json()

    assert isinstance(booking_data, dict)
    assert "firstname" in booking_data
    assert "lastname" in booking_data
    assert "bookingdates" in booking_data

    print("Booking ID:", booking_id)
    print("Booking Details:", booking_data)


@pytest.mark.regression
@pytest.mark.booking
def test_get_booking_with_invalid_id(booking_api):

    invalid_booking_id = 999999999

    response = booking_api.get_booking_by_id(
        invalid_booking_id,
        timeout=30
    )

    ResponseValidator.validate_status_code(response, 404)

    print("Invalid Booking ID:", invalid_booking_id)
    print("Response Status:", response.status_code)
