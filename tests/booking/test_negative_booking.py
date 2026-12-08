import  pytest

@pytest.mark.regression
@pytest.mark.booking
def test_update_booking_without_authentication(booking_api):

    # Get an existing booking ID
    booking_ids = booking_api.get_all_bookings(timeout=30).json()

    assert len(booking_ids) > 0

    booking_id = booking_ids[0]["bookingid"]

    update_data = {
        "firstname": "Unauthorized",
        "lastname": "User",
        "totalprice": 1000,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    # Attempt update without authentication
    response = booking_api.update_booking(
        booking_id,
        update_data,
        timeout=30
    )

    print("Status Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code == 403
