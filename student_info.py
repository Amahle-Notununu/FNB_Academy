# Collect personal information from the user
first_name = input("Enter your first name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age (in years): "))
favourite_number = float(input("Enter your favourite number: "))

# Display a formatted greeting using an f-string
full_name = f"{first_name} {surname}"
print(f"\nWelcome, {full_name}!")

# Display the name in UPPERCASE and Title Case
print("Name in UPPERCASE:", full_name.upper())
print("Name in Title Case:", full_name.title())

# Calculate and display the age in months
age_in_months = age * 12
print(f"Your age in months: {age_in_months}")

# Round the favourite number to 2 decimal places
rounded_number = round(favourite_number, 2)
print(f"Your favourite number rounded to 2 decimal places: {rounded_number}")

# Print the data type of each collected value
print("\nData Types:")
print("First Name:", type(first_name))
print("Surname:", type(surname))
print("Age:", type(age))
print("Favourite Number:", type(favourite_number))
