# Get two numbers using float(input())
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\n--- Calculator Results ---")

# Do basic arithmetic operations
addition = round(num1 + num2, 2)
subtraction = round(num1 - num2, 2)
multiplication = round(num1 * num2, 2)

#  Do division
if num2 != 0:
    division = round(num1 / num2, 2)
    floor_division = round(num1 // num2, 2)
    modulus = round(num1 % num2, 2)
else:
    division = "Error (division by zero)"
    floor_division = "Error (division by zero)"
    modulus = "Error (division by zero)"

# Display results in a formatted table using f-strings
print(f"{'Operation':<15}{'Result'}")
print("-" * 30)
print(f"{'Addition':<15}{addition}")
print(f"{'Subtraction':<15}{subtraction}")
print(f"{'Multiplication':<15}{multiplication}")
print(f"{'Division':<15}{division}")
print(f"{'Floor Division':<15}{floor_division}")
print(f"{'Modulus':<15}{modulus}%")
