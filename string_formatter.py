#collect first name, last name, bio message
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
bio = input("Enter a short bio message: ")

# Create a username (first initial + last name, all lowercase)
username = (first_name[0] + last_name).lower()

#Format the full name in Title Case
full_name = f"{first_name} {last_name}".title()

# Clean up the bio (strip whitespace)
clean_bio = bio.strip()

# Count characters in the bio
bio_length = len(clean_bio)

# Replace 'I am' with 'I’m'
formatted_bio = clean_bio.replace("I am", "I'm")

# Step 7: Display all output using f-strings
print("\n--- User Profile ---")
print(f"Username: {username}")
print(f"Full Name: {full_name}")
print(f"Bio: {formatted_bio}")
print(f"Bio Character Count: {bio_length}")
