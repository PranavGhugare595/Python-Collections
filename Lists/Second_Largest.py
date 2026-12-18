
# Find the second-largest number in a list

numbers = [10, 25, 5, 40, 15, 30]

largest = None
second_largest = None

for num in numbers:
    if largest is None or num > largest:
        second_largest = largest
        largest = num

    elif num != largest and (second_largest is None or num > second_largest):
        second_largest = num

print("Original List:", numbers)
print("Largest Number:", largest)
print("Second Largest Number:", second_largest)
