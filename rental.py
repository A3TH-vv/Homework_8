
class Rental:
    def __init__(self, rental_id, customer, car, start_date, end_date):
        self.rental_id = rental_id
        self.customer = customer
        self.car = car
        self.start_date = start_date
        self.end_date = end_date

    def generate_confirmation(self):
        print("\n===== Оренда підтверджена =====")
        print(f"Клієнт: {self.customer.name}")
        print(f"Автомобіль: {self.car.make} {self.car.model} ({self.car.year})")
        print(f"Період: {self.start_date} - {self.end_date}")
        print(f"ID оренди: {self.rental_id}")
        print("===============================\n")