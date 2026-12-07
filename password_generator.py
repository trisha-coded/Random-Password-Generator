import secrets
import string
try:
    length = int(input("Enter password length: "))

    if length <= 0:
        print("Password length must be greater than zero.")
        exit()
except ValueError:
    print("Please enter a valid number.")
    exit()
characters=""
uppercase = input("Include uppercase letters? (yes/no): ").lower()
lowercase = input("Include lowercase letters? (yes/no): ").lower()
numbers = input("Include numbers? (yes/no): ").lower()
symbols = input("Include special characters? (yes/no): ").lower()
required_characters = []
if uppercase == "yes":
    characters += string.ascii_uppercase
    required_characters.append(secrets.choice(string.ascii_uppercase))
if lowercase == "yes":
    characters += string.ascii_lowercase
    required_characters.append(secrets.choice(string.ascii_lowercase))
if numbers == "yes":
    characters += string.digits
    required_characters.append(secrets.choice(string.digits))
if symbols == "yes":
    characters += string.punctuation
    required_characters.append(secrets.choice(string.punctuation))
if characters == "":
    print("Please select at least one character type.")
    exit()
if length < len(required_characters):
    print("Password length is too short for the selected character types.")
    exit()
password_list = required_characters.copy()
for i in range(length - len(password_list)):
    password_list.append(secrets.choice(characters))
secrets.SystemRandom().shuffle(password_list)
password = "".join(password_list)
print("Generated Password:", password)