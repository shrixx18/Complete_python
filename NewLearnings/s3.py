# a pair is nothing but a tupple of two elements
a, b = 12, 6
pair = (a, b)
# print(pair)

# union of two lists


class Solution:
    def findUnion(self, a, b):
        # code here
        union_list = list(set(a).union(set(b)))
        return union_list


x = [1, 2, 3]
y = [4, 5, 6]
x.extend(y)
print(x)
x.insert(2, 18)
print(x)
x.remove(1)
print(x)


min_val = float('inf')     # For finding min, use this as starting max
max_val = float('-inf')    # For finding max, use this as starting min


# reverse a number

class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        new_x = 0

        while x != 0:
            digit = x % 10
            new_x = new_x * 10 + digit
            x = x // 10

        new_x *= sign

        if new_x < -2**31 or new_x > 2**31 - 1:
            return 0
        return new_x
