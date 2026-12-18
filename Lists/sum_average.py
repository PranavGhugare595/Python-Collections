# Calculate sum and average of list elements

numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total = total + num

average = total / len(numbers)

print("List:", numbers)
print("Sum:", total)
print("Average:", average)
