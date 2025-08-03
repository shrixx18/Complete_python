# print("They said \"hello fuck you!\"")
# a, b = 12, 21
# print(a)
# print(" ")
# print(b)
# a, b = b, a
# print(a)
# print(" ")
# print(b)

# print(type(a))
# print(True or False)

# def greet(name):
#     msg = "Hello ," + name + "!"
#     print(msg)


# nam = "Shriverdhan"
# greet(nam)


# def add(x, y):
#     return (x+y)


# x = add(10, 8)
# print(x)

# for i in reversed(range(10, 20)):
#     print(i)

x = int(input("Enter a number to check if its prime or not !"))
count = 0
for i in range(1, x+1):
    if (x % i == 0):
        count = count + 1

if (count > 2):
    print("The entered number is not prime !")

else:
    print("the number is prime !")
