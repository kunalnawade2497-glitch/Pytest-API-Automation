import  pytest

@pytest.mark.smoke
@pytest.mark.booking
def test_get_all_bookings(booking_api):

    response = booking_api.get_all_bookings(timeout=30)

    print("Status Code:", response.status_code)
    print("Total Bookings:", len(response.json()))

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_booking_by_id(booking_api):

    booking_ids = booking_api.get_all_bookings(timeout=30).json()

    assert len(booking_ids) > 0

    booking_id = booking_ids[0]["bookingid"]

    response = booking_api.get_booking_by_id(
        booking_id,
        timeout=30
    )

    print("Booking ID:", booking_id)
    print("Response:", response.json())

    assert response.status_code == 200
    assert isinstance(response.json(), dict)
