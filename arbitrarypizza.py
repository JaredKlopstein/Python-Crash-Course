def make_pizza(size,*toppings):
    print(f"\nWe are making your {size} inch pizza!")
    for topping in toppings:
        print(f"Adding {topping}")
    print(f"Your pizza is ready!")

make_pizza(12, 'pepperoni')
make_pizza(10, 'pepperoni', 'cheese', 'sausage')

