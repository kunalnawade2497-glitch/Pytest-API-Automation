
import pytest

from utils.data_reader import read_json
from utils.response_validator import ResponseValidator


@pytest.mark.regression
@pytest.mark.booking
def test_complete_booking_crud_flow(authenticated_booking_api):

    booking_data = read_json("booking_data.json")

    create_data = booking_data["valid_booking"]
    update_data = booking_data["updated_booking"]

    booking_id = None

    try:
        # STEP 1: POST - Create booking
        create_response = authenticated_booking_api.create_booking(
            create_data,
            timeout=30
        )

        ResponseValidator.validate_status_code(create_response, 200)

        booking_id = create_response.json()["bookingid"]

        print("\nSTEP 1: Booking created:", booking_id)

        # STEP 2: GET - Retrieve booking
        get_response = authenticated_booking_api.get_booking_by_id(
            booking_id,
            timeout=30
        )

        ResponseValidator.validate_status_code(get_response, 200)

        retrieved_booking = get_response.json()

        assert retrieved_booking["firstname"] == create_data["firstname"]

        print("STEP 2: Booking retrieved successfully")

        # STEP 3: PUT - Update complete booking
        put_response = authenticated_booking_api.update_booking(
            booking_id,
            update_data,
            timeout=30
        )

        ResponseValidator.validate_status_code(put_response, 200)

        updated_booking = put_response.json()

        assert updated_booking["firstname"] == update_data["firstname"]
        assert updated_booking["lastname"] == update_data["lastname"]
        assert updated_booking["totalprice"] == update_data["totalprice"]

        print("STEP 3: Booking updated successfully using PUT")

        # STEP 4: PATCH - Update selected fields
        patch_data = {
            "firstname": "Kunal_E2E",
            "additionalneeds": "Dinner"
        }

        patch_response = authenticated_booking_api.partial_update_booking(
            booking_id,
            patch_data,
            timeout=30
        )

        ResponseValidator.validate_status_code(patch_response, 200)

        patched_booking = patch_response.json()

        assert patched_booking["firstname"] == "Kunal_E2E"
        assert patched_booking["additionalneeds"] == "Dinner"

        print("STEP 4: Booking partially updated using PATCH")

        # STEP 5: GET - Verify final booking details
        final_response = authenticated_booking_api.get_booking_by_id(
            booking_id,
            timeout=30
        )

        ResponseValidator.validate_status_code(final_response, 200)

        final_booking = final_response.json()

        assert final_booking["firstname"] == "Kunal_E2E"
        assert final_booking["lastname"] == update_data["lastname"]

        print("STEP 5: Final booking details verified")

    finally:
        # STEP 6: DELETE - Cleanup
        if booking_id is not None:

            delete_response = authenticated_booking_api.delete_booking(
                booking_id,
                timeout=30
            )

            assert delete_response.status_code == 201

            print("STEP 6: Booking deleted successfully")

            # Verify deletion
            verify_response = authenticated_booking_api.get_booking_by_id(
                booking_id,
                timeout=30
            )

            ResponseValidator.validate_status_code(verify_response, 404)

            print("STEP 7: Booking deletion verified")
