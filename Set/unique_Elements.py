
# Find unique elements in two lists

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

unique = set(list1).symmetric_difference(set(list2))

print("First List:", list1)
print("Second List:", list2)
print("Unique Elements:", unique)
