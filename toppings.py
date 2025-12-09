available_toppings = ['mushrooms', 'olives', 'green peppers', 'pepperoni',
                      'pineapple', 'extra cheese']


def pizza_order(requested_toppings):
    for requested_topping in requested_toppings:
        if requested_topping in available_toppings:
            print(f"Adding {requested_topping}")
        else:
            print(f"Sorry we are out of {requested_topping}")

pizza_order(['mushrooms', 'pickles'])

