import string
import secrets

print("================================")
print("     SECURE PASSWORD GENERATOR")
print("================================")

# Ask the user for password length
length = int(input("Enter password length: "))

# Check minimum length
if length < 4:
    print("Password length should be at least 4 characters.")
else:
    # Create a collection of letters, numbers and symbols
    characters = string.ascii_letters + string.digits + string.punctuation

    # Generate the password
    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    # Display the password
    print("\nYour generated password is:")
    print(password)
    print("\nPassword generated successfully!")
