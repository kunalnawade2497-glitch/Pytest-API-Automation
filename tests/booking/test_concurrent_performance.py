
import pytest
import requests

from concurrent.futures import ThreadPoolExecutor, as_completed
from time import perf_counter

from config.settings import BASE_URL


@pytest.mark.regression
@pytest.mark.booking
def test_concurrent_booking_requests():

    total_users = 10
    endpoint = f"{BASE_URL}/booking"

    def send_request(user_id):

        start_time = perf_counter()

        try:
            # Independent HTTP session for each request
            with requests.Session() as session:

                response = session.get(
                    endpoint,
                    timeout=30
                )

                response_time = perf_counter() - start_time

                return {
                    "user_id": user_id,
                    "status_code": response.status_code,
                    "response_time": response_time,
                    "success": response.status_code == 200
                }

        except requests.RequestException as error:

            response_time = perf_counter() - start_time

            return {
                "user_id": user_id,
                "status_code": None,
                "response_time": response_time,
                "success": False,
                "error": str(error)
            }

    results = []

    test_start_time = perf_counter()

    # Execute requests concurrently
    with ThreadPoolExecutor(max_workers=total_users) as executor:

        futures = [
            executor.submit(send_request, user_id)
            for user_id in range(1, total_users + 1)
        ]

        for future in as_completed(futures):

            result = future.result()
            results.append(result)

            print(
                f"User {result['user_id']} | "
                f"Status: {result['status_code']} | "
                f"Response Time: {result['response_time']:.3f}s"
            )

    total_execution_time = perf_counter() - test_start_time

    successful_requests = [
        result for result in results if result["success"]
    ]

    failed_requests = [
        result for result in results if not result["success"]
    ]

    response_times = [
        result["response_time"] for result in results
    ]

    average_response_time = sum(response_times) / len(response_times)

    print("\n========== PERFORMANCE SUMMARY ==========")
    print("Total Users:", total_users)
    print("Successful Requests:", len(successful_requests))
    print("Failed Requests:", len(failed_requests))
    print(f"Average Response Time: {average_response_time:.3f}s")
    print(f"Total Execution Time: {total_execution_time:.3f}s")
    print("=========================================")

    # Assertions
    assert len(results) == total_users
    assert len(failed_requests) == 0
    assert all(
        result["status_code"] == 200 for result in results
    )
