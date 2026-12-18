
# Find common elements between two tuples

tuple1 = (10, 20, 30, 40, 50)
tuple2 = (30, 40, 50, 60, 70)

common = tuple(set(tuple1).intersection(set(tuple2)))

print("First Tuple:", tuple1)
print("Second Tuple:", tuple2)
print("Common Elements:", common)
