""" This module contains a function throw used by the dice
to give a number greater than or equal to 1 or less than or equal
to 6.
"""


print("Welcome to the dice app made by NIT up to 6")


import random

def throw() -> int:
    """Throw function to get an number between 1 to 6.
    
    return int: a number between 0 and 7
    """
    return random.randint(1, 6)

if __name__ == "__main__":
    print(throw())
