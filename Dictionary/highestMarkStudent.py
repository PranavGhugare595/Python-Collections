
# Find the student with the highest marks

students = {
    "Rahul": 85,
    "Pranav": 92,
    "Priya": 88,
    "Vaishnavi": 95
}

topper = max(students, key=students.get)

print("Student Marks:", students)
print("Topper:", topper)
print("Highest Marks:", students[topper])
