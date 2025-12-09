cash = {
    'name' : 'Cash',
    'type' : 'Dog',
    'age' : 6,
    'color' : 'grey',
    'activity' : 'nap'
}

draco = {
    'name' : 'Draco',
    'type' : 'Dog',
    'age' : 3,
    'color' : 'black',
    'activity' : 'whine'
}

fred = {
    'name' : 'Fred',
    'type' : 'Cat',
    'age' : 1,
    'color' : 'white',
    'activity' : 'eat'
}

billy = {
    'name' : 'Billy',
    'type' : 'Bird',
    'age' : 7,
    'color' : 'red',
    'activity' : 'chirp'
}

pets = [cash,draco,fred,billy]

for pet in pets:
    print(f"Pet's name is : {pet['name']}")
    print(f"\tPet type is : {pet['type']}")
    print(f"\tPet's age is : {pet['age']}")
    print(f"\tPet's color is : {pet['color']}")
    print(f"\tPet's favorite activity is : {pet['activity']}")