#Write a Python Program to create a Guess the number game. 
# You can use different modules and functions to create this game. 
# Every time the user guesses wrong, drop a hint. You can drop additional hints as well.

import random

num = random.randint(0,101)

choice = int(input("Enter a number: "))

while choice != num:
    if choice > num:
        print("The number was too high. Guess again. ")
    elif choice < num:
        print("The number is too low. Guess again.")
    choice = int(input("Enter a number: "))
else:
    print("That is the correct number!")