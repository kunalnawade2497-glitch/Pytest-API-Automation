
import pytest

from utils.response_validator import ResponseValidator


@pytest.mark.regression
@pytest.mark.booking
def test_get_booking_api_response_time(booking_api):

    response_times = []

    total_requests = 5
    maximum_response_time = 10

    for request_number in range(1, total_requests + 1):

        response = booking_api.get_all_bookings(timeout=30)

        # Validate API response
        ResponseValidator.validate_status_code(response, 200)

        # Measure response time
        response_time = response.elapsed.total_seconds()

        response_times.append(response_time)

        # Validate individual response time
        ResponseValidator.validate_response_time(
            response,
            maximum_response_time
        )

        print(
            f"Request {request_number}: "
            f"{response_time:.3f} seconds"
        )

    # Calculate performance metrics
    average_response_time = sum(response_times) / len(response_times)
    maximum_actual_time = max(response_times)
    minimum_actual_time = min(response_times)

    print("\nPerformance Summary")
    print("-------------------")
    print("Total Requests:", total_requests)
    print(f"Average Response Time: {average_response_time:.3f} seconds")
    print(f"Maximum Response Time: {maximum_actual_time:.3f} seconds")
    print(f"Minimum Response Time: {minimum_actual_time:.3f} seconds")

    assert maximum_actual_time < maximum_response_time
