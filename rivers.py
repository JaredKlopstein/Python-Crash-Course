rivers = {
    'nile': 'Egypt',
    'amazon': 'Brazil',
    'yangtze': 'China'
}

for key,value in rivers.items():
    print(f"The {key} river is located in {value}")

for river in rivers.keys():
    print(river)

for country in rivers.values():
    print(country)

