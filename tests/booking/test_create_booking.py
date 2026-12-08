from utils.fake_data import generate_booking_data


def test_create_booking(booking_api):

    booking_data = generate_booking_data()

    response = booking_api.create_booking(booking_data)

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["bookingid"] is not None

    assert response_data["booking"]["firstname"] == booking_data["firstname"]
    assert response_data["booking"]["lastname"] == booking_data["lastname"]

    print("Generated Booking Data:", booking_data)
    print("Created Booking ID:", response_data["bookingid"])

    # Cleanup: Delete the created booking
    booking_id = response_data["bookingid"]
    booking_api.delete_booking(booking_id)