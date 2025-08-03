# dictionaries

menu = {"pizza": 4.00,
        "sabzi": 3.00,
        "hotdog": 3.00,
        "coldrink": 5.00,
        "pasta": 1.00,
        "lemonade": 3.00}

cart = []
total = 0
print("--------MENU---------")
for key, value in menu.items():
    print(f"{key:10} - {value}")
print("---------------------")

while True:
    food = input("enter an item to select (q/Q to quit):").lower()
    if food == 'q':
        break
    elif menu.get(food) is not None:
        cart.append(food)
print(cart)
print("-----------------YOUR CART-----------------")
for food in cart:
    total = total + menu.get(food)
    print(food, end=' ')
print()

print(f"total : Rs {total}")
