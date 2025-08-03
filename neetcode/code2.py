# def check_balance(n):
#     if n < 100:
#         print("Fool you are low on balance !")
#     else:
#         print("Go ahead")


# check_balance(99)
# check_balance(101)


# for i in range(5):
#     print("Hey there !")


# for i in range(20, 9, -1):
#     print(i)

# for i in reversed(range(20, 10)):
#     print(i)


str = "Hii Deva !"
# for i in range(len(str)):
#     print(str[i])

# print(str[::-1])

# name = "Siri"
# age = 22
# print("Hii {} you are {} years old".format(name, age))


# def count_x(nums: list, x: int) -> int:
#     res = 0
#     for x in nums:
#         res += 1
#     return res


# print(count_x([1, 2, 3, 4, 5, 6, 5, 8, 5], 5))
# print(count_x([4, 2, 3, 4, 5, 6, 4, 8, 9], 4))


# mylist = [1, 2, 3, 4, 5]
# lsnew = [23, 8, 1, 4, 5]
# # mylist.append(lsnew)
# for num in lsnew:
#     mylist.append(num)
# print(mylist)

# words = ["hello", "world", "python", "hello", "world"]
# myset = set()
# for w in words:
#     if w in myset:
#         print("Duplicates present !", w)
#     else:
#         myset.add(w)

# print(myset)

# mydict = {"a": 1, "b": 2, "c": 3, "d": 4}
# for key in mydict:
#     value = mydict[key]
#     print(key, ":", value)

# try:
#     result = 10 / 0
# except Exception as error:
#     print("Error occurred:", error)


x = 7
y = 3
print(x/y)
print(x//y)
print(x % y)
