active = True

while active:
    answer = int(input(f"What is your age?"))
    if answer < 3:
        print('Ticket cost is free!')
        break
    elif answer < 12:
        print('Ticket cost is $10!')
        break
    else:
        print("Ticket cost is $12!")
        break

    