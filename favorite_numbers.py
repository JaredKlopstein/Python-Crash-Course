numbers = {
    'bill' : [0,2,3],
    'phil' : [33,1],
    'sam' : [7],
    'joe' : [1,19,100],
    'roger' : [99],
}

for name, favorite_numbers in numbers.items():
    print(f"These are {name} favorite numbers")
    for number in favorite_numbers:
        print(number)

