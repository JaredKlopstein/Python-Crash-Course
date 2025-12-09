pizzas = ['Pepperoni', 'BBQ Chicken', 'Meat Lovers']

for pizza in pizzas:
    print(f"I like {pizza} pizza!")

print(f"{pizzas[0]} is a great classic pizza")
print(f"{pizzas[1]} is a great twist on pizza")
print(f"{pizzas[2]} is my all timet favoritie pizza")
print("Pizza is amazing! I love it so much!")

friend_pizza = pizzas[:]

pizzas.append('Veggie')
friend_pizza.append('Cheese')

print(pizzas)
print(friend_pizza) 