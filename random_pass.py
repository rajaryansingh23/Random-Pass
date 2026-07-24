import random
import string

# Ask the user for password length
length = int(input("Enter the length of the password: "))

# Define all characters
all_characters = (
    string.ascii_lowercase +
    string.ascii_uppercase +
    string.digits +
    string.punctuation
)

# Generate password
password = "".join(random.choices(all_characters, k=length))

# Display password
print("\nGenerated Password:", password)