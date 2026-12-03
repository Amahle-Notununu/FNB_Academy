# Store contacts as a list of dictionaries
contacts = []

# Function to add a contact
def add_contact(name, phone, email):
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    print(f"\nContact '{name}' added successfully!")

# Function to search for a contact by name
def search_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None

# Function to delete a contact by name
def delete_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            print(f"\nContact '{name}' deleted successfully!")
            return
    print(f"\nContact '{name}' not found.")

# Function to view all contacts
def view_all():
    if not contacts:
        print("\nNo contacts available.")
    else:
        print("\n===== CONTACT LIST =====")
        for i, contact in enumerate(contacts, start=1):
            print(f"{i}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")

# Menu loop
while True:
    print("\n--- Contact Book Menu ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. View All Contacts")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        add_contact(name, phone, email)

    elif choice == "2":
        name = input("Enter name to search: ")
        contact = search_contact(name)
        if contact:
            print(f"\nFound Contact: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
        else:
            print(f"\nContact '{name}' not found.")

    elif choice == "3":
        name = input("Enter name to delete: ")
        delete_contact(name)

    elif choice == "4":
        view_all()

    elif choice == "5":
        print("\nExiting Contact Book. Goodbye!")
        break

    else:
        print("\nInvalid choice. Please enter a number between 1 and 5.")
