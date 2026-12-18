
# Count character frequency in a string

text = "pranav"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print("String:", text)
print("Character Frequency:", frequency)
