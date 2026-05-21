import random
import string

print("Password Generator")

length = int(input("Enter password length: "))

use_digits = input("Include numbers? (yes/no): ")
use_symbols = input("Include symbols? (yes/no): ")

characters = string.ascii_letters

if use_digits.lower() == "yes":
    characters += string.digits

if use_symbols.lower() == "yes":
    characters += string.punctuation

password = ''.join(random.choice(characters) for i in range(length))

print("Generated Password:", password)