# -*- coding: utf-8 -*-
"""
We can generate a random password in various ways, but I'll demonstrate two approaches today. The first method uses the string library to obtain letters, digits, and symbols. In contrast, the second method manually defines the letters, digits, and special characters without relying on any external libraries.
"""

# Using the string library
import random
import string

def generate_password(length):
    # Define the characters to use in the password
    letters = string.ascii_letters  # Uppercase and lowercase letters
    digits = string.digits          # Digits (0-9)
    symbols = string.punctuation    # Special characters (like !, @, #, etc.)

    # Combine all the characters into one list
    all_characters = letters + digits + symbols

    # Randomly choose 'length' characters from the combined list
    password = ''.join(random.choice(all_characters) for _ in range(length))

    return password

# Get the desired password length from the user
password_length = int(input("Enter the desired password length: "))

# Generate and print a random password
print("Generated password:", generate_password(password_length))





# Using manually defined characters
import random

def generate_password(length):
    # Manually define the characters to use in the password
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'  
    digits = '0123456789'                                             
    symbols = '!@#$%^&*()-_=+[]{};:,.<>?/|`~'                         

    # Combine all the characters into one string
    all_characters = letters + digits + symbols

    # Randomly choose 'length' characters from the combined string
    password = ''.join(random.choice(all_characters) for _ in range(length))

    return password

# Get the desired password length from the user
password_length = int(input("Enter the desired password length: "))

# Generate and print a random password
print("Generated password:", generate_password(password_length))