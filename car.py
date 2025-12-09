class Car:

    def __init__(self,make,model,year):
        self.make = make
        self.model = model 
        self.year = year
        self.odemeter = 0

    def get_descriptive_name(self):
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    
    def read_odemeter(self):
        print(f"This car has {self.odemeter} miles on it.")

    def update_odemeter(self,mileage):
        if mileage > self.odemeter:
            self.odemeter = mileage
        else:
            print(f"You can't roll back the mileage!")

    def increment_odemeter(self,miles):
        self.odemeter += miles
        
    def fill_gas_tank(self):
        print('Gas tank filled!')

class Battery:
    """A simple attempt to model a battery for an electric car"""

    def __init__(self,battery_size=40):
        self.battery_size = battery_size

    def describe_battery(self):
        print(f"This car has a {self.battery_size}-kWh battery")

    def get_range(self):
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225

        print(f"This car can go about {range} miles!")

    def upgrade_battery(self):
        if self.battery_size < 65:
            self.battery_size = 65
            print('Battery upgraded!')
        else: 
            print('Battery already upgraded!')

class ElectricCar(Car):
    def __init__(self,make,model,year):
        """Initialize attributes from parent class, then class specific"""
        super().__init__(make,model,year)
        self.battery = Battery()
    
    def fill_gas_tank(self):
        print('Electric cars do not use gas!')
