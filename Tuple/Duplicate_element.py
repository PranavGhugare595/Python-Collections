# Find duplicate elements in a tuple

numbers = (10, 20, 30, 10, 40, 20, 50, 30)

duplicates = []

for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

print("Tuple:", numbers)
print("Duplicate Elements:", duplicates)