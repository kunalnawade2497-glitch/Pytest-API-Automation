
import pytest

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "firstname, lastname, totalprice",
    [
        ("Kunal", "Automation", 1500),
        ("Rahul", "Testing", 2000),
        ("Amit", "QAEngineer", 2500)
    ]
)
def test_create_booking_parameterized(
    authenticated_booking_api,
    firstname,
    lastname,
    totalprice
):

    booking_data = {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": totalprice,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    # Create booking
    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    assert response.status_code == 200

    booking_id = response.json()["bookingid"]

    try:
        response_data = response.json()

        assert response_data["booking"]["firstname"] == firstname
        assert response_data["booking"]["lastname"] == lastname
        assert response_data["booking"]["totalprice"] == totalprice

        print("Booking ID:", booking_id)
        print("Firstname:", firstname)
        print("Lastname:", lastname)

    finally:
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201
