from restaraunt import Restaurant

class IceCreamStand(Restaurant):

    def __init__(self,restaurant_name,cuisine_type,flavors):
        super().__init__(restaurant_name,cuisine_type)
        self.flavors = flavors

    def describe_flavors(self):
        print(f"Here is a list of flavors we have at {self.restaurant_name} ")
        for flavor in self.flavors:
            print(f"\t{flavor}")
            
mcdonalds = Restaurant("McDonald's", 'american')
subway = Restaurant("Subway", 'subs')
chilis = Restaurant("Chili's", 'american')

mullens = IceCreamStand("Mullens","ice cream",['vanilla', 'chocolate', 'strawberry'])
mullens.describe_flavors()

print(mcdonalds.restaurant_name)
print(mcdonalds.cuisine_type)

mcdonalds.describe_restaurant()
subway.describe_restaurant()
chilis.describe_restaurant()

mullens.describe_flavors()
