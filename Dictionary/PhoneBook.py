
# Create a phone book application

phone_book = {
    "Rahul": "9876543210",
    "Pranav": "9876501234",
    "Vaishnavi": "9876512345"
}

name = input("Enter name to search: ")

if name in phone_book:
    print("Phone Number:", phone_book[name])
else:
    print("Contact not found")
