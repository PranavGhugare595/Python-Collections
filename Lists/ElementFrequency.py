# Find the frequency of each element in a list

numbers = [10, 20, 10, 30, 20, 10, 40, 30]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] = frequency[num] + 1
    else:
        frequency[num] = 1

print("Original List:", numbers)
print("Frequency of elements:")

for key, value in frequency.items():
    print(key, ":", value)
