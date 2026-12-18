
# Update an element in a tuple

numbers = (10, 20, 30, 40, 50)

# Convert tuple into list
temp = list(numbers)

# Update element at index 2
temp[2] = 100

# Convert list back into tuple
numbers = tuple(temp)

print("Updated Tuple:", numbers)
