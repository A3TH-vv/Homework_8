class Car:
    def __init__(self, car_id, make, model, year, available=True):
        self.car_id = int(car_id)
        self.make = make
        self.model = model
        self.year = int(year)
        self.available = bool(available)

    def mark_as_rented(self):
        self.available = False

    def mark_as_available(self):
        self.available = True
