class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def sit(self):
            print(f"{self.name} sat down!")

    def roll_over(self):
            print(f"{self.name} rolled over!")

cash = Dog('Cash', 3)

print(cash.name)
cash.sit()
cash.roll_over()

class Cat:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def meow(self):
         print(f"{self.name} meowed!")


penny = Cat('Penny', 7)

penny.meow()