"""Q2. Create Abstract class Vehicle with: (4 Marks)
• Abstract methods: start(), stop(), fuel_type()
Create 3 child classes:
• Car → 'Car started' / 'Petrol'
• Bike → 'Bike started' / 'Petrol'
• Tesla → 'Tesla started' / 'Electric'
Create objects and call all methods.
"""

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    def stop(self):
        pass
    def fuel_type(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")
    def stop(self):
        print("Car stopped")
    def fuel_type(self):
        print("Petrol")

class Bike(Vehicle):
    def start(self):
        print("Bike started")
    def stop(self):
        print("Bike stopped")
    def fuel_type(self):
        print("Petrol")

class Tesla(Vehicle):
    def start(self):
        print("Tesla started")
    def stop(self):
        print("Tesla stopped")
    def fuel_type(self):
        print("Electric")


car = Car()
car.start()
car.stop()
car.fuel_type()

bike = Bike()
bike.start()
bike.stop()
bike.fuel_type()

tesla = Tesla()
tesla.start()
tesla.stop()
tesla.fuel_type()
