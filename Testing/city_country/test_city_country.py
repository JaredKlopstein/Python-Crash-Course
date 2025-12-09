from city_functions import city_country

def test_city_country():
    """Do cities like Tokyo, Japan work?"""
    name = city_country('tokyo', 'japan')
    assert name == "Tokyo, Japan"

def test_city_country_population():
    "Do cities like Tokyo, Japan, 300_000 work?"
    name = city_country('tokyo', 'japan', '300000')
    assert name == "Tokyo, Japan - Population 300000"