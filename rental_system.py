import pandas as pd

from rental import Rental
from car import Car
from playlist_service import PlaylistService


class RentalSystem:
    def __init__(self, csv_file="cars.csv"):
        self.csv_file = csv_file
        self.cars = []
        self.rentals = []
        self.playlist_service = PlaylistService()
        self.load_cars()

    def load_cars(self):
        df = pd.read_csv(self.csv_file)
        self.cars = []
        for _, row in df.iterrows():
            car = Car(
                row['id'],
                row['make'],
                row['model'],
                row['year'],
                available=(str(row['available']).lower() == 'yes')
            )
            self.cars.append(car)

    def save_cars(self):
        df = pd.DataFrame([{
            'id': car.car_id,
            'make': car.make,
            'model': car.model,
            'year': car.year,
            'available': 'yes' if car.available else 'no'
        } for car in self.cars])
        df.to_csv(self.csv_file, index=False)

    def list_available_cars(self):
        available = [car for car in self.cars if car.available]
        if not available:
            print("Немає доступних авто")
        else:
            print("Доступні автомобілі:")
            print(f"{'ID':<5} {'Марка та модель':<25} {'Рік':<5}")
            print("-" * 40)
            for car in available:
                print(f"{car.car_id:<5} {car.make} {car.model:<20} {car.year:<5}")
        return available

    def create_rental(self, customer, car_id, start_date, end_date):
        car = next((c for c in self.cars if c.car_id == car_id), None)
        if not car:
            print("Автомобіль не знайдено.")
            return None
        if not car.available:
            print("Автомобіль вже заброньований.")
            return None

        car.mark_as_rented()
        self.save_cars()

        rental_id = len(self.rentals) + 1
        rental = Rental(rental_id, customer, car, start_date, end_date)
        self.rentals.append(rental)
        return rental

    def add_playlist_option(self, rental, playlist_name):
        playlist_link = self.playlist_service.get_playlist_link(playlist_name)
        if not playlist_link:
            return False

        rental.set_playlist_option(playlist_name, playlist_link)
        return True

    def cancel_rental(self, car_id):
        rental = next((r for r in self.rentals if r.car.car_id == car_id), None)
        if rental:
            rental.car.mark_as_available()
            self.save_cars()
            self.rentals.remove(rental)
            return True
        return False
