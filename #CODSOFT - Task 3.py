#CODSOFT - Task 3
#CODSOFT - Task 3: Password Generator
#Created by Sanjana

import random
import string

print("--- PASSWORD GENERATOR ---")

while True:
    length = input("Enter password length (e.g. 8, 12): ").strip()
    
    if length == "0" or length == "Exit":
        print("Bye!")
        break
    
    if not length.isdigit():
        print("Please enter a number only!")
        continue
    
    #Letters + Numbers + Symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for i in range(length))
    
    print(f"Your Generated Password is: {password}")
    
    again = input("Generate another? (yes/no): ").strip().lower()
    if again == "yes" or again == "y":
        continue
    else:
        print("Bye!")
        break