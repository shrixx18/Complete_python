foods = []
prices = []
total = 0

while True:
    food = input("Enter a food or Q/q to quit: ")
    if food == 'Q' or food == 'q':
        break
    else:
        price = int(input(f"enter the price of the {food} "))
        foods.append(food)
        prices.append(price)

print("-----------YOUR CART------------")

for food in foods:

    print(food, end=' ')
print()
for price in prices:
    print(price, end=' ')

print(f"total = {sum(prices)}")
