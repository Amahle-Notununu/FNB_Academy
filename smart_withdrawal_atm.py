
# Set a fixed balance
balance = 500

# Ask user for withdrawal amount
withdrawal = float(input("Enter amount to withdraw:R "))

# Apply conditional logic
if withdrawal <= 0:
    print("Invalid amount. You must withdraw more than R0.")
elif withdrawal <= balance:
    balance -= withdrawal
    print(f"Withdrawal successful! Remaining balance: R{balance:.2f}")
else:
    print("Declined. Insufficient funds.")
