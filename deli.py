sandwich_orders = ['italian','pastrami','meatball', 'ham', 'pastrami', 'pastrami','cheese', 'tuna salad']
finished_sandwiches = []

print("Unfortunately we are out of pastrami right now!")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
    
while sandwich_orders:
    current_sandwich = sandwich_orders.pop()
    print(f"I have made your {current_sandwich} sandwich!")
    finished_sandwiches.append(current_sandwich)

print(f"\nI have made the following sandwich orders:")
for sandwhich in finished_sandwiches:
    print(sandwhich.title())
