class Car:
    total_car = 0

    def __init__(self, b, m):
        self.__brand = b
        self.model = m
        Car.total_car += 1

    def get_brand(self):
        return self.__brand

    def full_name(self):
        return f"{self.__brand} {self.model}"

    def fuel_type(self):
        return "Gasoline"

    @staticmethod
    def gen_desc():
        return "Cars are means of transport"


class ElectricCar(Car):
    def __init__(self, b, m, bat_size):
        super().__init__(b, m)
        self.battery_size = bat_size

    def fuel_type(self):
        return "Electric"


# my_tesla = ElectricCar("Tesla", "Model S", "85kWh")
# print(isinstance(my_tesla, Car))
# print(isinstance(my_tesla, ElectricCar))
# print(my_tesla.brand)
# print(my_tesla.get_brand())
# print(my_tesla.fuel_type())

# safari = Car("tata", "safari")
# fortuner = Car("toyota", "fortuner")
# print(fortuner.full_name())
# print(fortuner.fuel_type())
# print(safari.fuel_type())
# print(Car.total_car)
# print(Car.gen_desc())
# my_car = Car("Toyota", "Corolla")
# print(my_car.brand)
# print(my_car.model)
# print(my_car.full_name())
# my_new_car = Car("Honda", "Civic")
# print(my_new_car.brand)

class Battery:
    def battery_info(self):
        return "Battery info: 100kWh"


class Engine:
    def Engine_info(self):
        return "Engine info: 2.0L Turbo"


class ElectricCar2(Battery, Engine, Car):
    pass


my_new_tesla = ElectricCar2("Tesla", "Model S")
print(my_new_tesla.Engine_info())
print(my_new_tesla.battery_info())
