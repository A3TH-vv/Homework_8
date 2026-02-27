from car import Car
from customer import Customer
from rental_system import RentalSystem

rental_system = RentalSystem()

car1 = Car(1, "Toyota", "Corolla", 2022)
car2 = Car(2, "BMW", "X5", 2023)

rental_system.add_car(car1)
rental_system.add_car(car2)


customer = Customer(1, "Іван Петренко", "AB123456")

customer.view_available_cars(rental_system)

customer.book_car(rental_system, car1)