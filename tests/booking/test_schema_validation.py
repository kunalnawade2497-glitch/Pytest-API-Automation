
import pytest

from utils.response_validator import ResponseValidator
from utils.schema_validator import SchemaValidator


@pytest.mark.regression
@pytest.mark.booking
def test_booking_response_schema(booking_api):

    # Get all booking IDs
    response = booking_api.get_all_bookings(timeout=30)

    ResponseValidator.validate_status_code(response, 200)

    booking_ids = response.json()

    assert len(booking_ids) > 0

    # Get first booking ID
    booking_id = booking_ids[0]["bookingid"]

    # Get booking details
    booking_response = booking_api.get_booking_by_id(
        booking_id,
        timeout=30
    )

    ResponseValidator.validate_status_code(booking_response, 200)

    # Validate complete response schema
    SchemaValidator.validate_schema(
        booking_response.json(),
        "booking_schema.json"
    )

    print("Booking ID:", booking_id)
    print("Schema validation successful")
    print("Booking Response:", booking_response.json())
