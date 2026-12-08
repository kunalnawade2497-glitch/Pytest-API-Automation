
from utils.data_reader import read_json


def test_update_booking_with_authentication(authenticated_booking_api):

    # Read test data from JSON
    booking_data = read_json("booking_data.json")

    create_data = booking_data["valid_booking"]
    update_data = booking_data["updated_booking"]

    # Create booking
    create_response = authenticated_booking_api.create_booking(
        create_data,
        timeout=30
    )

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    try:
        # Update booking
        update_response = authenticated_booking_api.update_booking(
            booking_id,
            update_data,
            timeout=30
        )

        assert update_response.status_code == 200

        response_data = update_response.json()

        assert response_data["lastname"] == update_data["lastname"]
        assert response_data["totalprice"] == update_data["totalprice"]

        print("Booking ID:", booking_id)
        print("Updated Booking:", response_data)

    finally:
        # Delete test booking
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201
