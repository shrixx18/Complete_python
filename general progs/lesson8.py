# w = float(input("enter your weight : "))
# u = input("Kilograms or pounds(k / l) ?: ")
# if u == "k":
#     w = w*2.205
#     u = "lbs"
#     print(f"Your weight is {w} {u}")
# elif u == "l":
#     w = w / 2.205
#     u = "Kgs"
#     print(f"Your weight is {w} {u}")
# else:
#     print(f"{u} was not valid unit")


# Alt + 0176 =
unit = input("Is this temp in Celsius or Fahrenheit (C/F): ")
temp = float(input("Enter the temperature : "))

if unit == "C":
    temp = round((9*temp)/5 + 32, 1)
    print(f"The temperature in Farenhite is : {temp} deg F")
elif unit == "F":
    temp = round((temp - 32)*5/9, 1)
    print(f"The temperature in celsius is {temp} deg C")
else:
    print(f"{unit} is an invalid unit of measurement !")
