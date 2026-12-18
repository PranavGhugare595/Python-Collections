# Find common elements between two lists
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = set(list1).intersection(set(list2))

print("First List:", list1)
print("Second List:", list2)
print("Common Elements:", common)
