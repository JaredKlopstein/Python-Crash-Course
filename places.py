favorite_places = {
    'Jared' : ['North Carolina', 'San Diego', 'Charleston'],
    'Sam' : ['Costa Rica', 'Florida'],
    'Ronald' : ['Home'],
}

for name, place_info in favorite_places.items():
    print('\n')
    if len(place_info) > 1:
        print(f"These are {name}'s favorite places")
        for place in place_info:
            print(place)
    else:
        print(f"This is {name}'s favorite place")
        print(place)