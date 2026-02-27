class Car:
    def __init__(self, car_id, make, model, year, available=True):
        self.car_id = car_id
        self.make = make
        self.model = model
        self.year = year
        self.available = available

    def mark_as_rented(self):
        self.available = False

    def mark_as_available(self):
        self.available = True