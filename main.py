from customer import Customer
from rental_system import RentalSystem
from datetime import datetime


def input_datetime(prompt):
    while True:
        date_str = input(prompt).strip()
        try:
            dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
            if dt < datetime.now():
                print("Дата та час вже пройшли! Введіть майбутню дату.")
                continue
            return dt
        except ValueError:
            print("Невірний формат! Використовуйте YYYY-MM-DD HH:MM")


def input_car_id(prompt):
    while True:
        car_id_str = input(prompt).strip()
        if car_id_str.isdigit():
            return int(car_id_str)
        else:
            print("Невірний ID! Введіть лише цифри.")


def input_existing_car_id(rental_system, prompt):
    while True:
        car_id = input_car_id(prompt)
        if any(car.car_id == car_id for car in rental_system.cars):
            return car_id
        else:
            print("Автомобіль з таким ID не знайдено. Спробуйте ще раз.")


def ask_playlist_option(rental_system):
    while True:
        add_playlist = input("Бажаєте додати опцію 'Ідеальний Плейлист'? (y/n): ").strip().lower()
        if add_playlist == "n":
            return None
        if add_playlist == "y":
            break
        print("Будь ласка, введіть 'y' або 'n'.")

    options = rental_system.playlist_service.get_available_options()
    print("Оберіть настрій/жанр:")
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:
        choice = input("Введіть номер опції: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        print("Невірний вибір. Спробуйте ще раз.")


rental_system = RentalSystem()
customer = Customer(1, "Іван Петренко", "AB123456")


while True:
    print("\n--- Система прокату ---")
    print("1. Переглянути доступні авто")
    print("2. Забронювати авто")
    print("3. Вийти")
    choice = input("Оберіть дію (1-3): ").strip()

    if choice == "1":
        customer.view_available_cars(rental_system)
    elif choice == "2":
        customer.view_available_cars(rental_system)
        car_id = input_existing_car_id(rental_system, "Введіть ID авто для бронювання: ")
        start_datetime = input_datetime("Дата та час початку (YYYY-MM-DD HH:MM): ")
        end_datetime = input_datetime("Дата та час кінця (YYYY-MM-DD HH:MM): ")

        while end_datetime <= start_datetime:
            print("Дата кінця повинна бути пізніше дати початку!")
            end_datetime = input_datetime("Дата та час кінця (YYYY-MM-DD HH:MM): ")

        selected_playlist = ask_playlist_option(rental_system)
        customer.book_car(rental_system, car_id, start_datetime, end_datetime, selected_playlist)
    elif choice == "3":
        print("Вихід із системи. До побачення!")
        break
    else:
        print("Невірна опція! Введіть 1, 2 або 3.")
