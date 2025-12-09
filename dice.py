from random import randint

class Dice:

    def __init__(self,sides=6):
        self.sides = sides

    def describe_die(self):
        print(f"This dice has {self.sides} sides!")

    def roll_die(self):
        print(f"You rolled a {randint(1,self.sides)}")

dice = Dice()

dice.describe_die()
dice.roll_die()

dice10 = Dice(10)
dice10.describe_die()
dice10.roll_die()

dice20 = Dice(20)
dice20.describe_die()
dice20.roll_die()