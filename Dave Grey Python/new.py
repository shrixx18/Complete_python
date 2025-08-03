# def is_even(number):
#     if (number % 2 == 0):
#         return True
#     return False


# num = 12
# print(is_even(num))
# for x in range(10):
#     for y in range(x):
#         print(y)

# strings are immutable
# fruit = "Mangosteen"
# print(fruit[1:4])
# print(fruit[:5])
# print(fruit[5:])
# print(fruit[:5] + fruit[5:])
# print(fruit[-1:5])

# animals = "lions tigers and bears"
# print("the index is : " + str(animals.index("bears")))

# print("ass" in animals)


# format method
# example = "format() method"

# formatted_string = "this is an example of using the {} on a string".format(
#     example)
# print(formatted_string)

# Weather = "Rainfall"
# print(Weather[:4])


def nametag(first_name, last_name):
    return ("{} {}.".format(first_name, last_name[0]))


print(nametag("Jane", "Smith"))
# Should display "Jane S."
print(nametag("Francesco", "Rinaldi"))
# Should display "Francesco R."
print(nametag("Jean-Luc", "Grand-Pierre"))
# Should display "Jean-Luc G."
