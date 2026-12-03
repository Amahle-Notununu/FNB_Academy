# Ask the user how many kilometers they want to drive
kilometers = float(input("Enter the number of kilometers you want to drive: "))

#Ask for the current petrol price per liter
petrol_price = float(input("Enter the current petrol price per liter (e.g., 22.45): "))

# Assume car uses 1 liter per 10 km
liters_needed = kilometers / 10

# Calculate total cost
total_cost = round(liters_needed * petrol_price, 2)

# Step 5: Display result using f-string
print("\n--- Fuel Cost Estimate ---")
print(f"Distance to drive: {kilometers} km")
print(f"Liters needed: {liters_needed:.2f} L")
print(f"Petrol price: R{petrol_price:.2f} per liter")
print(f"Total cost: R{total_cost:.2f}")
