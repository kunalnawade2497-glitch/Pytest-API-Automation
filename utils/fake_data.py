from faker import Faker

fake = Faker()


def generate_booking_data():

    return {
        "firstname": fake.first_name(),
        "lastname": fake.last_name(),
        "totalprice": fake.random_int(min=100, max=10000),
        "depositpaid": fake.boolean(),
        "bookingdates": {
            "checkin": fake.date_between(
                start_date="today",
                end_date="+30d"
            ).isoformat(),
            "checkout": fake.date_between(
                start_date="+31d",
                end_date="+60d"
            ).isoformat()
        },
        "additionalneeds": fake.random_element(
            elements=("Breakfast", "Lunch", "Dinner", "None")
        )
    }