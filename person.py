person = {
    'first_name' : 'Jared',
    'last_name' : 'Klopstein',
    'age' : 30,
    'city' : 'Watertown'
}

print(person['first_name'])
print(person['last_name'])
print(person['age'])
print(person['city'])
print('\n')
people = {
    'jared' : {
    'first_name' : 'Jared',
    'last_name' : 'Klopstein',
    'age' : 30,
    'city' : 'Watertown'
    },
    'william' : {
    'first_name' : 'William',
    'last_name' : 'Rogers',
    'age' : 48,
    'city' : 'Las Vegas'
    },
    'bill' : {
    'first_name' : 'Bill',
    'last_name' : 'Crondel',
    'age' : 39,
    'city' : 'Miami'
    }
}

for person,person_info in people.items():
    print(f"\nName: {person.title()}")
    print(f"Full name is {person_info['first_name']} {person_info['last_name']}")
    print(f"Age is {person_info['age']}")
    print(f"City of residence is {person_info['city']}")

