def where_city_is(city):
    if city in ("London", "Northampton"):
        print(f"  {city.capitalize()} is in Uk.")
    elif city in ('Phillaur', "New Delhi"):
        print(f" {city. capitalize()} is in India.")
    elif city in ("Moscow"):
        print(f"{city.capitalize()} is in Russia")
    elif city in ('Tokyo' , "Kyoto"):
        print(f"{city.capitalize()} is in Japan")
    elif city in ("New York"):
        print(f"{city.capitalize()} is in the USA")
    elif city in ("Madrid"):
        print(f"{city.capitalize()} is in Spain")
    elif city in ("Paris"):
        print(f"{city.capitalize()} is in France")
    elif city in ("Canberra"):
        print(f"{city.capitalize()} is in Australia")
    elif city in ("Ottawa"):
        print(f"{city.capitalize()} is in Canada")
    else:
        print(f"Opps {city} is not found.")
