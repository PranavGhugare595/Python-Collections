
# Find missing numbers in a list

numbers = [1, 2, 4, 6, 7, 10]

missing = []

for num in range(min(numbers), max(numbers) + 1):
    if num not in numbers:
        missing.append(num)

print("Original List:", numbers)
print("Missing Numbers:", missing)
