
# Compare unique characters in two strings

str1 = "hello"
str2 = "world"

set1 = set(str1)
set2 = set(str2)

common = set1.intersection(set2)
unique = set1.symmetric_difference(set2)

print("First String:", str1)
print("Second String:", str2)
print("Common Characters:", common)
print("Unique Characters:", unique)
