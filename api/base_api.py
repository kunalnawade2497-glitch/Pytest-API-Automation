
import requests

from config.settings import BASE_URL
from utils.logger import get_logger


class BaseAPI:

    SENSITIVE_HEADERS = {
        "authorization",
        "cookie",
        "set-cookie"
    }

    def __init__(self, base_url=BASE_URL):

        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.logger = get_logger(self.__class__.__name__)

    def _request(self, method, endpoint, **kwargs):

        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        request_headers = kwargs.get("headers", {})

        # Hide sensitive request headers
        safe_headers = {
            key: (
                "*****"
                if key.lower() in self.SENSITIVE_HEADERS
                else value
            )
            for key, value in request_headers.items()
        }

        self.logger.info(
            "Sending %s request to %s",
            method,
            url
        )

        if safe_headers:
            self.logger.info(
                "Request Headers: %s",
                safe_headers
            )

        try:

            response = self.session.request(
                method,
                url,
                **kwargs
            )

            self.logger.info(
                "Response Status: %s",
                response.status_code
            )

            self.logger.info(
                "Response Time: %.3f seconds",
                response.elapsed.total_seconds()
            )

            if response.status_code >= 400:

                self.logger.warning(
                    "API returned error status: %s",
                    response.status_code
                )

            return response

        except requests.RequestException:

            self.logger.exception(
                "API request failed: %s %s",
                method,
                url
            )

            raise

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self._request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)

    def close(self):

        self.session.close()

        self.logger.info("API session closed")
