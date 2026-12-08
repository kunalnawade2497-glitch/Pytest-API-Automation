
from api.base_api import BaseAPI


class AuthAPI(BaseAPI):

    def create_token(self, username, password, **kwargs):

        payload = {
            "username": username,
            "password": password
        }

        return self.post(
            "/auth",
            json=payload,
            **kwargs
        )
