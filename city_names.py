def city_country(name,country):
    return f"{name.title()}, {country.title()}"

country1 = city_country('santiago', 'chile')
print(country1)
country2 = city_country('milwaukee', 'the united states')
print(country2)
country3 = city_country('tokyo', 'japan')
print(country3)