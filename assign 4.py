
students = [
    {"name": "Ali", "grades": [95, 90, 85]},
    {"name": "Mohamed", "grades": [72, 80, 85]},
    {"name": "Sara", "grades": [90, 85, 77]}
]
print("Student Averages:")
for student in students:
    average = sum(student["grades"]) / len(student["grades"])
    print(f"{student['name']}: {average}")
