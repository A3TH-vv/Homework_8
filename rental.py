class Rental:
    def __init__(self, rental_id, customer, car, start_date, end_date):
        self.rental_id = rental_id
        self.customer = customer
        self.car = car
        self.start_date = start_date
        self.end_date = end_date

    def generate_confirmation(self):
        print("Метод буде реалізовано пізніше.")