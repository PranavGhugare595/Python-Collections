
# Sort a dictionary by values

students = {
    "Rahul": 85,
    "Pranav": 92,
    "Priya": 78,
    "Vaishnavi": 95
}

sorted_students = dict(sorted(students.items(), key=lambda x: x[1]))

print("Original Dictionary:", students)
print("Sorted Dictionary:", sorted_students)
