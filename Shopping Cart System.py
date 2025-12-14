cart = {}

while True:
    item = input("Add item (or done): ")
    if item == "done":
        break
    price = int(input("Enter price: "))
    cart[item] = price

print("\nYour Cart:")
for item, price in cart.items():
    print(item, "=", price)

print("Total Bill:", sum(cart.values()))
