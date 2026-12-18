
# Create a product inventory system

inventory = {
    "Laptop": 10,
    "Mouse": 25,
    "Keyboard": 15,
    "Monitor": 8
}

print("Product Inventory:")

for product, quantity in inventory.items():
    print(product, ":", quantity)

product = input("Enter product name: ")

if product in inventory:
    print("Available Quantity:", inventory[product])
else:
    print("Product not found")
