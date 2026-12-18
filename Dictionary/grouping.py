
# Group students by courses

students = {
    "Rahul": "Python",
    "Pranav": "Java",
    "Vaishnavi": "Python",
    "Sneha": "Java",
    "Rohit": "Python"
}

courses = {}

for name, course in students.items():
    courses.setdefault(course, []).append(name)

print("Students Grouped by Courses:")

for course, names in courses.items():
    print(course, ":", names)
