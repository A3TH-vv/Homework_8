class Rental:
    def __init__(self, rental_id, customer, car, start_date, end_date):
        self.rental_id = rental_id
        self.customer = customer
        self.car = car
        self.start_date = start_date
        self.end_date = end_date

        # Опція "Ідеальний Плейлист"
        self.playlist_name = None
        self.playlist_link = None

    def set_playlist_option(self, playlist_name, playlist_link):
        self.playlist_name = playlist_name
        self.playlist_link = playlist_link

    def generate_confirmation(self):
        print("\n===== Оренда підтверджена =====")
        print(f"Клієнт: {self.customer.name}")
        print(f"Автомобіль: {self.car.make} {self.car.model} ({self.car.year})")
        print(f"Період: {self.start_date} - {self.end_date}")
        print(f"ID оренди: {self.rental_id}")

        if self.playlist_name and self.playlist_link:
            print(f"Опція: Ідеальний Плейлист (\"{self.playlist_name}\")")
            print(f"Посилання на плейлист: {self.playlist_link}")

        print("===============================\n")
