print("Welcome to country finder")
print("Country finder will tell you which continent the country is in.")
print("This application only has countries in Asia and Europe")
ASIAN_COUNTRIES = ("India", "Bangladesh", "China", "Nepal", "Russia", "Bhutan", "Pakistan","Japan","Kazthstan,","Israel","Iran","Syria","Thailand")
EUROPE_COUNTRIES = ("United Kingdom", "France","Russia", "Germany", "Lithuania","Norway", "Switzerland", "Italy","Greece", "Scotland","Northern Ireland", "Ireland","Iceland","Denmark")     


def which_continent_country_is_in(country):
    selected_country = country.lower().capitalize()

    if selected_country in ASIAN_COUNTRIES:
        print("This country is in Asia")
    elif selected_country in EUROPE_COUNTRIES:
        print("This country is in Europe")
    else:
        print("Oops! Not found. Error Code:93493 means NOT REGISTERED") 
        print("Please go to error checker to check other errors which is in Nit.") 
        print("Nit is the main app which was creater of this app.")
        print("In NIT you can use all apps created by NIT")

if __name__ == "main":
    answer = input("What is the country?  ")
    which_continent_country_is_in(answer)
