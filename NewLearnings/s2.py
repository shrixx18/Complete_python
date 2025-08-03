arr = tuple(map(int, input().split()))
myset = set(arr)
if (len(myset) == len(arr)):
    print(True)
else:
    print(False)
