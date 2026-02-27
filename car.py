class Car:
    def __init__(self, car_id, brand, model, year, is_available=True):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.year = year
        self.is_available = is_available

    def mark_as_rented(self):
        print("Метод буде реалізовано пізніше.")

    def mark_as_available(self):
        print("Метод буде реалізовано пізніше.")