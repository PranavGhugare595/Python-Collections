
# Store and display multiple student records

students = {
    101: {"name": "Rahul", "marks": 85},
    102: {"name": "Pranav", "marks": 92},
    103: {"name": "Vaishnavi", "marks": 88}
}

print("Student Records:")

for roll_no, details in students.items():
    print("Roll Number:", roll_no)
    print("Name:", details["name"])
    print("Marks:", details["marks"])
    print()
