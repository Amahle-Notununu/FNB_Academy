#Create a dictionary of contacts
contacts = {
    "Amahle": "0821112222",
    "Thandwa": "0832223333",
    "Lerato": "0844445555"
}

#Ask the user for a name
name = input("Enter the name of the friend you want to look up: ").strip()

#Conditional check
if name in contacts:
    print(f"Found! {name}'s number is {contacts[name]}")
else:
    print("Contact not found.")
