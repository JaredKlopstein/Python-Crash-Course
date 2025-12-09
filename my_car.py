from car import Car, ElectricCar 

my_new_car = Car('ford','taurus', 2013)
electric_car = ElectricCar('nissan','leaf', 2024)

print(electric_car.get_descriptive_name())
print(my_new_car.get_descriptive_name())
my_new_car.odemeter = 23
my_new_car.read_odemeter()
my_new_car.update_odemeter(200)
my_new_car.read_odemeter()
my_new_car.update_odemeter(100)
my_new_car.increment_odemeter(250)
my_new_car.read_odemeter()
electric_car.battery.describe_battery()

my_new_car.fill_gas_tank()
electric_car.fill_gas_tank()

electric_car.battery.get_range()
electric_car.battery.upgrade_battery()
electric_car.battery.get_range()
