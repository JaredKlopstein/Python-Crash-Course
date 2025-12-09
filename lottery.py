from random import choice

lottery = [1,4,5,2,100,69,22,0,200,'f','q','i','a','w']

my_ticket = []
winning_ticket = [choice(lottery) for _ in range(4)]
count = 0

while my_ticket != winning_ticket:
    count += 1
    my_ticket = [choice(lottery) for _ in range(4)]

print(f"It took {count} attempts to match the winning ticket!")
