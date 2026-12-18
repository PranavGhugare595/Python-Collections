
# Find the smallest number in a list

numbers = [10, 25, 5, 40, 15, 30]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("List:", numbers)
print("Smallest number:", smallest)
