
import pytest

from utils.response_validator import ResponseValidator


@pytest.mark.smoke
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
@pytest.mark.booking
def test_get_booking_by_id(booking_api):

    response = booking_api.get_all_bookings(timeout=30)

    ResponseValidator.validate_status_code(response, 200)

    booking_ids = response.json()
    assert len(booking_ids) > 0

    booking_id = booking_ids[0]["bookingid"]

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


# --------------------------------------------------
# Request and Response Headers
# --------------------------------------------------

@pytest.mark.smoke
@pytest.mark.booking
def test_get_bookings_with_headers(booking_api):

    request_headers = {
        "Accept": "application/json"
    }

    response = booking_api.get_all_bookings(
        headers=request_headers,
        timeout=30
    )

    ResponseValidator.validate_status_code(response, 200)

    # Verify request header was sent
    assert response.request.headers["Accept"] == "application/json"

    # Verify response header
    ResponseValidator.validate_header(response, "Content-Type")

    content_type = response.headers["Content-Type"]

    assert "application/json" in content_type.lower()

    print("Request Headers:", response.request.headers)
    print("Response Content-Type:", content_type)


# --------------------------------------------------
# Query Parameter Validation
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
def test_get_bookings_with_query_parameters(authenticated_booking_api):

    booking_data = {
        "firstname": "Kunal_Query",
        "lastname": "Testing",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    # Create a booking for query testing
    create_response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    ResponseValidator.validate_status_code(create_response, 200)

    booking_id = create_response.json()["bookingid"]

    try:
        # Prepare query parameters
        query_parameters = {
            "firstname": "Kunal_Query",
            "lastname": "Testing"
        }

        # Send GET request with query parameters
        response = authenticated_booking_api.get_all_bookings(
            params=query_parameters,
            timeout=30
        )

        ResponseValidator.validate_status_code(response, 200)

        matching_bookings = response.json()

        matching_booking_ids = [
            booking["bookingid"] for booking in matching_bookings
        ]

        assert booking_id in matching_booking_ids

        print("Query Parameters:", query_parameters)
        print("Matching Booking IDs:", matching_booking_ids)

    finally:
        # Cleanup
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201

        print("Test booking deleted successfully")
