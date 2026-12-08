
class ResponseValidator:

    @staticmethod
    def validate_status_code(response, expected_status):
        assert response.status_code == expected_status, (
            f"Expected status {expected_status}, "
            f"but received {response.status_code}"
        )

    @staticmethod
    def validate_header(response, header_name):
        assert header_name in response.headers, (
            f"Header '{header_name}' not found"
        )

    @staticmethod
    def validate_json_key(response, key):
        response_data = response.json()

        assert key in response_data, (
            f"Key '{key}' not found in response"
        )

    @staticmethod
    def validate_data_type(response, key, expected_type):
        response_data = response.json()

        assert key in response_data

        assert isinstance(response_data[key], expected_type), (
            f"Expected {key} to be {expected_type.__name__}, "
            f"but received {type(response_data[key]).__name__}"
        )

    @staticmethod
    def validate_response_time(response, max_time):
        actual_time = response.elapsed.total_seconds()

        assert actual_time < max_time, (
            f"Response time {actual_time:.3f}s exceeded "
            f"maximum {max_time}s"
        )

    @staticmethod
    def validate_expected_value(response, key, expected_value):
        response_data = response.json()

        assert response_data.get(key) == expected_value, (
            f"Expected {key}={expected_value}, "
            f"but received {response_data.get(key)}"
        )

    # --------------------------------------------------
    # New Custom Assertions
    # --------------------------------------------------

    @staticmethod
    def validate_response_is_json(response):
        content_type = response.headers.get("Content-Type", "")

        assert "application/json" in content_type.lower(), (
            f"Expected JSON response, but received {content_type}"
        )

        try:
            response.json()
        except ValueError as error:
            raise AssertionError(
                "Response body is not valid JSON"
            ) from error

    @staticmethod
    def validate_json_keys(response, expected_keys):
        response_data = response.json()

        missing_keys = [
            key for key in expected_keys
            if key not in response_data
        ]

        assert not missing_keys, (
            f"Missing JSON keys: {missing_keys}"
        )

    @staticmethod
    def validate_response_not_empty(response):
        assert response.content, "Response body is empty"

    @staticmethod
    def validate_list_not_empty(response):
        response_data = response.json()

        assert isinstance(response_data, list), (
            "Expected response to contain a list"
        )

        assert len(response_data) > 0, (
            "Response list is empty"
        )

    @staticmethod
    def validate_response_contains(response, expected_text):
        assert expected_text in response.text, (
            f"Expected text '{expected_text}' not found in response"
        )
