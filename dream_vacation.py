responses = {}
polling_active = True

while polling_active:
    name = input("What is your name?")
    response = input("What is your dream vacation?")

    #this adds the name and response to the dictionary
    responses[name] = response

    new_response = input('Is there another person to answer the poll?')

    if new_response == 'no':
        polling_active = False
    
    
print(f"\nPolling has closed!")
for name, vacation in responses.items():
    print(f"{name.title()} would like to go to {vacation.title()}")