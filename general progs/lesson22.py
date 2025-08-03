# import time


# def count(end, start=0):
#     for x in range(start, end + 1):
#         print(x)
#         time.sleep(1)
#     print("DONE !")


# count(10)

# *args = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-arguments


def add1(*args):
    total = 0
    for arg in args:
        total += arg
    return total


t = add1(1, 2, 3)
print(t)


# def display_name(*args):
#     for arg in args:
#         print(arg, end=" ")


# display_name("Dr.", "Gajsingh", "Pathak")


def print_address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} -> {value}")


print_address(street="249/2",
              city="Badwah",
              state="M.P",
              zip="56712")
