
from api.base_api import BaseAPI


class BookingAPI(BaseAPI):

    def get_all_bookings(self, **kwargs):
        return self.get("/booking", **kwargs)

    def get_booking_by_id(self, booking_id, **kwargs):
        return self.get(f"/booking/{booking_id}", **kwargs)

    def create_booking(self, booking_data, **kwargs):
        return self.post("/booking", json=booking_data, **kwargs)

    def update_booking(self, booking_id, booking_data, **kwargs):
        return self.put(
            f"/booking/{booking_id}",
            json=booking_data,
            **kwargs
        )

    def partial_update_booking(self, booking_id, booking_data, **kwargs):
        return self.patch(
            f"/booking/{booking_id}",
            json=booking_data,
            **kwargs
        )

    def delete_booking(self, booking_id, **kwargs):
        return self.delete(f"/booking/{booking_id}", **kwargs)

    def set_auth_token(self, token):
        self.session.cookies.set("token", token)

