import math as m
# for i in range(5, 1, -1):
#     print(i)
# print(m.fmod(5, 6))

# arr = [1, 2, 3, 4, 5]
# for i in range(len(arr)):
#     print(arr[i])

# for i in arr:
#     print(i)

# for i, n in enumerate(arr):
#     print(i, n)

# arr = [[i]*4 for i in range(5)]
# print(arr)

# strings = ["Hello", "This", "is", "a", "human !"]
# print("+".join(strings))
# print(" ".join(strings))
# print("".join(strings))

from collections import deque
queue = deque()
queue.append(1)
queue.append(2)
print(queue)

queue.appendleft(4)
queue.append(10)
print(queue)
print(queue.popleft())
print(queue.pop())
print(queue)
