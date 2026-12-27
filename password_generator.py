import random
import string

print("===== RANDOM PASSWORD GENERATOR =====")

length = int(input("Enter password length (minimum 8): "))

if length < 8:
    print("Password length must be at least 8.")

else:
    print("Choose character types:")
    print("1. Uppercase letters")
    print("2. Lowercase letters")
    print("3. Numbers")
    print("4. Symbols")

    choices = input("Enter choices (e.g. 1234): ")

    characters = ""

    if "1" in choices:
        characters += string.ascii_uppercase
    if "2" in choices:
        characters += string.ascii_lowercase
    if "3" in choices:
        characters += string.digits
    if "4" in choices:
        characters += string.punctuation

    if len(set(choices) - set("1234")) > 0 or not characters:
        print("Invalid character selection.")

    else:
        password = ''.join(
            random.choice(characters)
            for _ in range(length)
        )

        print("Your Password is:", password)