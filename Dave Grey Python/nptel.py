# def h(x):
#     (d, n) = (1, 0)
#     while d <= x:
#         (d, n) = (d*3, n+1)
#     return (n)


# print(h(27993))

# def g(n):
#     s = 0
#     for i in range(2, n):
#         if n % i == 0:
#             s = s+1
#     return (s)


# print(g(60) - g(48))

# n = 12
# i = 6
# d = n//i
# print(d)
# def f(n):
#     s = 0
#     for i in range(1, n+1):
#         if n//i == i and n % i == 0:
#             s = 1
#     return (s % 2 == 1)


# print(f(6))

# def foo(m):
#     if m == 0:
#         return (0)
#     else:
#         return (m+foo(m-1))


# print(foo(4))
x = [[3, 5], "mimsy", 2, "borogove", 1]
# print(x)
y = x[0:50]
# print(y)
z = y
w = x
# print(z)
# print(w)
x[1] = x[1][:5] + 'ery'
# print(x)
y[1] = 4
# print(y)
# w[1][:3] = 'fea'
# print(w)

# startmsg = "anaconda"
# endmsg = ""
# for i in range(1, 1+len(startmsg)):
#     endmsg = endmsg + startmsg[-i]

# print(endmsg)


# def matched(s):
#     count = 0
#     for char in s:
#         if char == '(':
#             count += 1
#         elif char == ')':
#             count -= 1
#             if count < 0:
#                 return False
#     return count == 0


# print(matched("zb%78"))
# print(matched("(7)(a"))
# print(matched("a)*(?"))

# def mystery(l):
#     if l == []:
#         return (l)
#     else:
#         return (mystery(l[1:])+l[:1])


# print(mystery([22, 14, 19, 65, 82, 55]))


# pairs = [(x, y) for x in range(4, 1, -1)
#          for y in range(5, 1, -1) if (x+y) % 3 == 0]
# print(pairs)

# wickets = {"Tests": {"Bumrah": [3, 5, 2, 3], "Shami": [4, 4, 1, 0], "Ashwin": [
#     2, 1, 7, 4]}, "ODI": {"Bumrah": [2, 0], "Shami": [1, 2]}}
# print(wickets["Tests"]["Bumrah"])
# wickets["ODI"]["Ashwin"] = [4, 4]
# print(wickets["ODI"]["Ashwin"])
# hundreds = {}
# hundreds["Tendulkar, international"] = 100
# hundreds["Tendulkar"] = {"international": 100}
# hundreds[("Tendulkar", "international")] = 100
# hundreds[["Tendulkar", "international"]] = 100  ---> its an error
# print(hundreds)
