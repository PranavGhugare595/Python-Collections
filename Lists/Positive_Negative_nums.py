
# Separate positive and negative numbers

numbers = [10, -5, 20, -15, 0, 30, -25]

positive = []
negative = []

for num in numbers:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)

print("Original List:", numbers)
print("Positive Numbers:", positive)
print("Negative Numbers:", negative)
