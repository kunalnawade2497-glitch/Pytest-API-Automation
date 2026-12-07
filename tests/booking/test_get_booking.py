
from api.base_api import BaseAPI


def test_base_api_get():

    api = BaseAPI()

    try:
        response = api.get("/booking", timeout=30)

        assert response.status_code == 200
        assert isinstance(response.json(), list)

        print("Base URL:", api.base_url)
        print("Status Code:", response.status_code)
        print("Total Bookings:", len(response.json()))

    finally:
        api.close()
