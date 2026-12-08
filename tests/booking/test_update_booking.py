
import pytest

from utils.data_reader import read_json
from utils.response_validator import ResponseValidator


@pytest.mark.regression
@pytest.mark.booking
def test_update_booking(authenticated_booking_api):

    # Read test data
    booking_data = read_json("booking_data.json")

    create_data = booking_data["valid_booking"]
    update_data = booking_data["updated_booking"]

    # Step 1: Create a booking
    create_response = authenticated_booking_api.create_booking(
        create_data,
        timeout=30
    )

    ResponseValidator.validate_status_code(create_response, 200)

    booking_id = create_response.json()["bookingid"]

    print("Created Booking ID:", booking_id)

    try:
        # Step 2: Update the complete booking using PUT
        update_response = authenticated_booking_api.update_booking(
            booking_id,
            update_data,
            timeout=30
        )

        ResponseValidator.validate_status_code(update_response, 200)

        updated_booking = update_response.json()

        # Step 3: Validate updated booking details
        assert updated_booking["firstname"] == update_data["firstname"]
        assert updated_booking["lastname"] == update_data["lastname"]
        assert updated_booking["totalprice"] == update_data["totalprice"]
        assert updated_booking["depositpaid"] == update_data["depositpaid"]
        assert updated_booking["bookingdates"] == update_data["bookingdates"]
        assert updated_booking["additionalneeds"] == update_data["additionalneeds"]

        print("Updated Booking:", updated_booking)

    finally:
        # Step 4: Cleanup
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201

        print("Booking deleted successfully")


@pytest.mark.regression
@pytest.mark.booking
def test_partial_update_booking(authenticated_booking_api):

    # Read test data
    booking_data = read_json("booking_data.json")
    create_data = booking_data["valid_booking"]

    # Step 1: Create a booking
    create_response = authenticated_booking_api.create_booking(
        create_data,
        timeout=30
    )

    ResponseValidator.validate_status_code(create_response, 200)

    booking_id = create_response.json()["bookingid"]

    print("Created Booking ID:", booking_id)

    try:
        # Step 2: Prepare partial update data
        partial_update_data = {
            "firstname": "Kunal_PATCH",
            "additionalneeds": "Dinner"
        }

        # Step 3: Send PATCH request
        patch_response = authenticated_booking_api.partial_update_booking(
            booking_id,
            partial_update_data,
            timeout=30
        )

        ResponseValidator.validate_status_code(patch_response, 200)

        updated_booking = patch_response.json()

        # Step 4: Validate updated fields
        assert updated_booking["firstname"] == "Kunal_PATCH"
        assert updated_booking["additionalneeds"] == "Dinner"

        # Step 5: Verify unchanged fields
        assert updated_booking["lastname"] == create_data["lastname"]
        assert updated_booking["totalprice"] == create_data["totalprice"]
        assert updated_booking["depositpaid"] == create_data["depositpaid"]

        print("PATCH Response:", updated_booking)

    finally:
        # Step 6: Cleanup
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201

        print("Booking deleted successfully")
