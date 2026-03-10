from rental_confirmation import RentalConfirmation


class Customer:
    def __init__(self, customer_id, name, driver_license):
        self.customer_id = customer_id
        self.name = name
        self.driver_license = driver_license

    def view_available_cars(self, rental_system):
        rental_system.list_available_cars()

    def book_car(self, rental_system, car_id, start_date, end_date, playlist_name=None):
        rental = rental_system.create_rental(self, car_id, start_date, end_date)
        if not rental:
            return None

        if playlist_name:
            rental_system.add_playlist_option(rental, playlist_name)

        confirmed = RentalConfirmation(rental, rental_system).confirm_rental()
        if confirmed:
            return rental
        return None
