import random
import string

print("===== Random Password Generator 🔐 =====")

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

all_characters = letters + numbers + symbols

length = int(input("Enter password length: "))
count = int(input("How many passwords do you want to generate? "))

print("\nGenerated Passwords:\n")

for i in range(count):
    password = ""
    for j in range(length):
        password += random.choice(all_characters)

    print(f"Password {i+1}: {password}")