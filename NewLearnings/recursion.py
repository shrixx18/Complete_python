# recursion

# def walk(steps):
#     if steps == 0:
#         return
#     print(f"You take step #{steps}")
#     walk(steps - 1)


# walk(500)


def factorial(n):

    if n == 1:
        return 1
    return n * factorial(n-1)


print(factorial(5))
