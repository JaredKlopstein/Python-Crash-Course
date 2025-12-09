class Restaurant:

    def __init__(self,restaurant_name,cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type} food")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open!")

    def set_number_served(self,customers):
        self.number_served = customers

    def increment_number_served(self,number):
        self.number_served += number

restaurant = Restaurant('KFC','southern-styled')
print(restaurant.number_served)
restaurant.number_served = 1
print(restaurant.number_served)

restaurant.set_number_served(99)
print(restaurant.number_served)

restaurant.increment_number_served(100)
print(f"{restaurant.restaurant_name} has served {restaurant.number_served} people today!")