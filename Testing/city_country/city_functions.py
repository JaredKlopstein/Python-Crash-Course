def city_country(city, country, population=''):
    """Format a city/country"""
    if population:
        formatted_value = f"{city}, {country} - Population {population}"
    else:
        formatted_value = f"{city}, {country}"
    return formatted_value.title()