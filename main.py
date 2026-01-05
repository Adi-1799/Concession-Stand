# Concession Stand just refers to the area in a cinema hall where you can buy some snacks.
# This program Showcases the use of Dictionaries

menu = {"Pizza": 4.00,
         "Nachos": 3.50,
         "Popcorn": 6.99,
         "Chips": 1.49,
         "Soda": 2.95,
         "Coffee": 3.65}

print("------- MENU -------")

for food, price in menu.items():
    print(f"{food:10}: ${price:.2f}")

print("----------------")

cart = []
total = 0

while True:
    item = input("Enter item to order ('q' to quit): ").capitalize()

    if item.lower() == "q":
        break
    elif item not in menu:
        print("Item Not Available!")
    else:
        cart.append(item)

print("------ YOUR ORDER ------")
for cart_item in cart:
    print(f"{cart_item:10}: ${menu[cart_item]:.2f}")
    total += menu[cart_item]
print("------------------------")
print(f"Your Total is: ${total:.2f}")