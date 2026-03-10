class RentalConfirmation:
    def __init__(self, rental, rental_system):
        self.rental = rental
        self.rental_system = rental_system

    def confirm_rental(self):
        print("\n=== Попереднє підтвердження оренди ===")
        print(f"Клієнт: {self.rental.customer.name}")
        print(f"Автомобіль: {self.rental.car.make} {self.rental.car.model} ({self.rental.car.year})")
        print(f"Період: {self.rental.start_date} - {self.rental.end_date}")

        if self.rental.playlist_name and self.rental.playlist_link:
            print(f"Опція: Ідеальний Плейлист (\"{self.rental.playlist_name}\")")
            print(f"Посилання: {self.rental.playlist_link}")

        print("======================================\n")

        while True:
            confirm = input("Підтвердити бронювання? (y/n): ").strip().lower()
            if confirm == "y":
                self.rental.generate_confirmation()
                return True
            if confirm == "n":
                self.rental_system.cancel_rental(self.rental.car.car_id)
                print("Бронювання не підтверджено. Авто залишається доступним.")
                return False

            print("Будь ласка, введіть 'y' або 'n'.")
