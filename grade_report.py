#Store students as a list of dictionaries
students = [
    {"name": "Amara", "maths": 85, "english": 78, "science": 92},
    {"name": "Sipho", "maths": 65, "english": 70, "science": 58},
    {"name": "Lerato", "maths": 45, "english": 55, "science": 60},
    {"name": "Thabo", "maths": 90, "english": 88, "science": 95},
    {"name": "Nomsa", "maths": 72, "english": 68, "science": 74}
]

results = []

#Iterate over students and calculate averages
for student in students:
    average = (student["maths"] + student["english"] + student["science"]) / 3

    #  Apply grade/status logic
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

    status = "Pass with distinction" if average>= 80 else "pass"
    if average < 50:
     print("Fail")

    #Build results list
    results.append({
        "name": student["name"],
        "average": round(average, 2),
        "grade": grade,
        "status": status
    })

#Calculate class statistics
class_average = sum(r["average"] for r in results) / len(results)
highest_mark = max(r["average"] for r in results)
lowest_mark = min(r["average"] for r in results)

# Display formatted class report
print("\n===== CLASS REPORT =====")
for r in results:
    print(f"Name: {r['name']}, Average: {r['average']}, Grade: {r['grade']}, Status: {r['status']}")

print("\n--- Class Statistics ---")
print(f"Class Average: {class_average:.2f}")
print(f"Highest Average: {highest_mark:.2f}")
print(f"Lowest Average: {lowest_mark:.2f}")

#  Search loop
while True:
    search_name = input("\nEnter a student name to search (or type 'stop' to exit): ").strip().lower()
    if search_name == "stop":
        print("Search ended.")
        break

    found = None
    for r in results:
        if r["name"].lower() == search_name:
            found = r
            break

    if found:
        print(f"Found: Name: {found['name']}, Average: {found['average']}, Grade: {found['grade']}, Status: {found['status']}")
    else:
        print(f"No student found with name '{search_name}'.")
