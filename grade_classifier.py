# Collect learner information
name = input("Enter learner's name: ")
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))

# Calculate average
average = (subject1 + subject2 + subject3) / 3

# Assign grade using conditionals
if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Assign status
status = "Pass" if average >= 50 else "Fail"

# Check for intervention flags
intervention_flags = []
if subject1 < 40:
    intervention_flags.append("Subject 1 needs intervention")
if subject2 < 40:
    intervention_flags.append("Subject 2 needs intervention")
if subject3 < 40:
    intervention_flags.append("Subject 3 needs intervention")

# Display formatted report card
print("\n===== REPORT CARD =====")
print(f"Learner Name: {name}")
print(f"Subject 1 Marks: {subject1}")
print(f"Subject 2 Marks: {subject2}")
print(f"Subject 3 Marks: {subject3}")
print(f"Average Marks: {average:.2f}")
print(f"Grade: {grade}")
print(f"Status: {status}")

# Display intervention notes if any
if intervention_flags:
    print("\nIntervention Required:")
    for flag in intervention_flags:
        print(f"- {flag}")
else:
    print("\nNo intervention required.")
