
# Find elements present in first list but not in second list

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60, 70]

result = set(list1) - set(list2)

print("First List:", list1)
print("Second List:", list2)
print("Result:", result)
