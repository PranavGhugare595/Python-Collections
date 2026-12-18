# Find the largest number in a list

numbers = [10, 25, 5, 40, 15, 30]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("List:", numbers)
print("Largest number:", largest)
