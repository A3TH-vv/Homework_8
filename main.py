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

        customer.book_car(rental_system, car_id, start_datetime, end_datetime)
    elif choice == "3":
        print("Вихід із системи. До побачення!")
        break
    else:
        print("Невірна опція! Введіть 1, 2 або 3.")