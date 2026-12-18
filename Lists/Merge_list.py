# Merge two lists into one list

list1 = [10, 20, 30, 40]
list2 = [50, 60, 70, 80]

merged = []

for num in list1:
    merged.append(num)

for num in list2:
    merged.append(num)

print("First List:", list1)
print("Second List:", list2)
print("Merged List:", merged)
