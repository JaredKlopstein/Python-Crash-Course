toppings = []
active = True

while active:
    answer = input('Enter a pizza topping or enter quit to finish: ')
    if answer == 'quit':
        break
    else:
        toppings.append(answer)
        print(f"We will add {answer} to your pizza")

print(f"Your pizza will have the following toppings: ")
for topping in toppings:
    print(topping)
