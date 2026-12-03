# Ask the user to input their secret password
password = input("Enter your secret password: ")

# Use .strip() to clean up accidental spaces
password = password.strip()

# Grab the first and last letters using indexing
first_letter = password[0].upper()
last_letter = password[-1].upper()

# Print a secure hint using an f-string
print(f"Your password hint: It starts with {first_letter} and ends with {last_letter}")
