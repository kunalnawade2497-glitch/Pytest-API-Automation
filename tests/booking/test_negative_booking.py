
import pytest

from api.booking_api import BookingAPI
from utils.data_reader import read_json
from utils.response_validator import ResponseValidator

# --------------------------------------------------
# Missing Authentication Token
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "operation",
    ["PUT", "PATCH", "DELETE"]
)
def test_write_operations_without_authentication(
    authenticated_booking_api,
    operation
):

    booking_data = read_json("booking_data.json")["valid_booking"]

    # Create booking using authenticated session
    create_response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    ResponseValidator.validate_status_code(create_response, 200)

    booking_id = create_response.json()["bookingid"]

    print("Created Booking ID:", booking_id)

    # Create a completely separate unauthenticated session
    unauthenticated_api = BookingAPI()

    try:

        if operation == "PUT":

            response = unauthenticated_api.update_booking(
                booking_id,
                booking_data,
                timeout=30
            )

        elif operation == "PATCH":

            response = unauthenticated_api.partial_update_booking(
                booking_id,
                {"firstname": "Unauthorized"},
                timeout=30
            )

        else:

            response = unauthenticated_api.delete_booking(
                booking_id,
                timeout=30
            )

        # Verify unauthorized operation is blocked
        ResponseValidator.validate_status_code(response, 403)

        print("Unauthorized operation blocked:", operation)

        # Verify booking still exists and its data is unchanged
        verify_response = authenticated_booking_api.get_booking_by_id(
            booking_id,
            timeout=30
        )

        ResponseValidator.validate_status_code(verify_response, 200)

        actual_booking = verify_response.json()

        assert actual_booking["firstname"] == booking_data["firstname"]
        assert actual_booking["lastname"] == booking_data["lastname"]

        print("Booking remains unchanged")

    finally:

        unauthenticated_api.close()

        # Cleanup using the authenticated session
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201

        print("Test booking deleted successfully")


# --------------------------------------------------
# Invalid Authentication Token
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
def test_update_booking_with_invalid_token(
    authenticated_booking_api
):

    booking_data = read_json("booking_data.json")["valid_booking"]

    # Create booking using valid authentication
    create_response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    ResponseValidator.validate_status_code(create_response, 200)

    booking_id = create_response.json()["bookingid"]

    # Create a separate API session with an invalid token
    invalid_token_api = BookingAPI()

    try:

        invalid_token_api.set_auth_token("invalid_token")

        response = invalid_token_api.update_booking(
            booking_id,
            booking_data,
            timeout=30
        )

        ResponseValidator.validate_status_code(response, 403)

        print("Invalid token rejected successfully")

        # Verify booking still exists
        verify_response = authenticated_booking_api.get_booking_by_id(
            booking_id,
            timeout=30
        )

        ResponseValidator.validate_status_code(verify_response, 200)

        actual_booking = verify_response.json()

        assert actual_booking["firstname"] == booking_data["firstname"]

        print("Booking remains unchanged")

    finally:

        invalid_token_api.close()

        # Cleanup using the original valid authenticated session
        delete_response = authenticated_booking_api.delete_booking(
            booking_id,
            timeout=30
        )

        assert delete_response.status_code == 201

        print("Test booking deleted successfully")


# --------------------------------------------------
# Missing Mandatory Fields
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "booking_data",
    [
        {
            "lastname": "Testing",
            "totalprice": 1500,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            }
        },
        {
            "firstname": "Kunal",
            "totalprice": 1500,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            }
        },
        {
            "firstname": "Kunal",
            "lastname": "Testing",
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            }
        }
    ],
    ids=[
        "missing-firstname",
        "missing-lastname",
        "missing-totalprice"
    ]
)
def test_create_booking_with_missing_fields(
    authenticated_booking_api,
    booking_data
):

    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    print("\nRequest Payload:", booking_data)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    # We are observing actual API behaviour here.
    # Do not assume the API rejects missing fields.
    assert response.status_code in (200, 400, 500)

    # Cleanup if the API unexpectedly accepts the request.
    if response.status_code == 200:

        response_data = response.json()
        booking_id = response_data.get("bookingid")

        if booking_id is not None:

            delete_response = authenticated_booking_api.delete_booking(
                booking_id,
                timeout=30
            )

            assert delete_response.status_code == 201

            print("Unexpectedly created booking cleaned up:", booking_id)



# --------------------------------------------------
# Invalid Data Type Testing
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "booking_data",
    [
        {
            "firstname": 12345,
            "lastname": "Testing",
            "totalprice": 1500,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            }
        },
        {
            "firstname": "Kunal",
            "lastname": "Testing",
            "totalprice": "invalid_price",
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            }
        },
        {
            "firstname": "Kunal",
            "lastname": "Testing",
            "totalprice": 1500,
            "depositpaid": "yes",
            "bookingdates": {
                "checkin": "2026-12-10",
                "checkout": "2026-12-15"
            }
        }
    ],
    ids=[
        "invalid-firstname-type",
        "invalid-totalprice-type",
        "invalid-depositpaid-type"
    ]
)
def test_create_booking_with_invalid_data_types(
    authenticated_booking_api,
    booking_data
):

    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    print("\nRequest Payload:", booking_data)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code in (200, 400, 500)

    # Clean up if the API accepts the invalid data
    if response.status_code == 200:

        response_data = response.json()
        booking_id = response_data.get("bookingid")

        if booking_id is not None:

            delete_response = authenticated_booking_api.delete_booking(
                booking_id,
                timeout=30
            )

            assert delete_response.status_code == 201

            print("Booking cleaned up:", booking_id)



# --------------------------------------------------
# Invalid Date Format Testing
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "checkin, checkout",
    [
        ("10-12-2026", "15-12-2026"),
        ("2026/12/10", "2026/12/15"),
        ("2026-13-40", "2026-14-45")
    ],
    ids=[
        "wrong-date-format",
        "slash-date-format",
        "invalid-date-values"
    ]
)
def test_create_booking_with_invalid_dates(
    authenticated_booking_api,
    checkin,
    checkout
):

    booking_data = {
        "firstname": "Kunal",
        "lastname": "DateTesting",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {
            "checkin": checkin,
            "checkout": checkout
        },
        "additionalneeds": "Breakfast"
    }

    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    print("\nCheck-in:", checkin)
    print("Check-out:", checkout)
    print("Status Code:", response.status_code)
    print("Response:", response.text)

    assert response.status_code in (200, 400, 500)

    # Cleanup if the API accepts the dates
    if response.status_code == 200:

        booking_id = response.json().get("bookingid")

        if booking_id is not None:

            delete_response = authenticated_booking_api.delete_booking(
                booking_id,
                timeout=30
            )

            assert delete_response.status_code == 201

            print("Booking cleaned up:", booking_id)


# --------------------------------------------------
# Empty Payload Testing
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "booking_data",
    [
        {},
        {"firstname": "Kunal"},
        {"bookingdates": {}}
    ],
    ids=[
        "completely-empty-payload",
        "only-firstname",
        "empty-bookingdates"
    ]
)
def test_create_booking_with_empty_payload(
    authenticated_booking_api,
    booking_data
):

    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    print("\nRequest Payload:", booking_data)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code in (200, 400, 500)

    # Cleanup if API accepts the payload
    if response.status_code == 200:

        booking_id = response.json().get("bookingid")

        if booking_id is not None:

            delete_response = authenticated_booking_api.delete_booking(
                booking_id,
                timeout=30
            )

            assert delete_response.status_code == 201

            print("Booking cleaned up:", booking_id)



# --------------------------------------------------
# Boundary Value Testing
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.booking
@pytest.mark.parametrize(
    "firstname, totalprice",
    [
        ("", 0),
        ("K", 1),
        ("Kunal" * 100, -1)
    ],
    ids=[
        "empty-name-zero-price",
        "single-character-name",
        "long-name-negative-price"
    ]
)
def test_create_booking_with_boundary_values(
    authenticated_booking_api,
    firstname,
    totalprice
):

    booking_data = {
        "firstname": firstname,
        "lastname": "BoundaryTesting",
        "totalprice": totalprice,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }

    response = authenticated_booking_api.create_booking(
        booking_data,
        timeout=30
    )

    print("\nFirstname length:", len(firstname))
    print("Total Price:", totalprice)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code in (200, 400, 500)

    # Cleanup if the API accepts the values
    if response.status_code == 200:

        booking_id = response.json().get("bookingid")

        if booking_id is not None:

            delete_response = authenticated_booking_api.delete_booking(
                booking_id,
                timeout=30
            )

            assert delete_response.status_code == 201

            print("Booking cleaned up:", booking_id)
