cities = {
    'milwaukee' : {
        'country' : 'USA',
        'population' : '556,111',
        'fact' : "Milwaukee is known as the 'Cream City' due to its historic cream-colored brick buildings and is home to the world's largest music festival, Summerfest.",
    },
    'chicago' : {
        'country' : 'USA',
        'population' : '2,746,388',
        'fact' : 'Chicago is the birthplace of the skyscraper, with the Home Insurance Building in 1885 being the first, and it reversed the flow of the Chicago River in 1900 to protect Lake Michigan from pollution.',
    },
    'detroit' : {
        'country' : 'USA',
        'population' : '645,705',
        'fact' : 'Detroit is the only major U.S. city located south of Canada and is the birthplace of Motown music, with Berry Gordy founding the label in 1959 that launched stars like Stevie Wonder and Diana Ross.',
    }
}

for city, city_info in cities.items():
    print(f"Information about {city}")
    print(f"\t{city} is located in the country of {city_info['country']}")
    print(f"\tThe population of {city} is {city_info['population']}")
    print(f"\tA fun fact about {city}: \n\t{city_info['fact']}")