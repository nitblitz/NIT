import random
from country_finder import which_continent_country_is_in
from country_finder import ASIAN_COUNTRIES
from country_finder import EUROPE_COUNTRIES
from questions import where_city_is
import city_finder

print("Welcome to a app called NIT")
print("In NIT app you can \n1. Find a city.\n2. Find a country.")

def intro():
    return input("Enter the number of your choice: ")

def do():
    answer = intro()
    if answer == "1":
        where_city_is
        city_name = input("Enter name of city    ")
        where_city_is(city_name)
        answer = intro()

    if answer == "2":
        value = input("What is the country?  ")
        which_continent_country_is_in(value)
        answer = intro()

    if answer == "Dice":
        print("Welcome to the dice app made by NIT up to 6")
        def roll() -> int:
         return random.randint(1, 6)
        if __name__ == "__main__":
            print(roll())            






    # if answer == "Error Checker":   
    #     print("Welcome to error checker.")
    #     print("In here you will be able to do report errors in our application.")







# if answer == "Exit":
#     print("You are now going to exit.")
#     exit()

if __name__ == "__main__":
    do()
