# users = ['Shri', 'Shubham', 'Rudra']
# data = ['Shri', 21, True]
# emplist = []
# print("Shri" in data)
# print(users[0])
# print(users[-2])
# print(users.index('Rudra'))
# print(users[0:2])
# print(users[1:])
# print(users[-3:-1])
# print(len(data))
# users.append('Sushmit')
# print(users)
# users += ['Stuti']
# print(users)
# users.extend(['Shruti', 'smruti'])
# print(users)
# users.insert(0, 'Bob')
# print(users)
# users[2:2] = ['Dev', 'Devyani']
# print(users)
# data.clear()
# print(data)
# users.sort()
# print(users)
# nums = [4, 42, 78, 1, 5]
# nums.reverse()
# print(nums)
# print(sorted(nums, reverse=True))
# print(nums)


# numscopy = nums.copy()
# mynums = list(nums)
# mycopy = nums[:]

# print(numscopy)
# print(mynums)
# print(mycopy)

# print(type(nums))
# # tuples

# mytuple = tuple(('Shri', 21, True))
# antupple = (1, 3, 4, 5, 6)
# print(type(mytuple))
# print(type(antupple))

# mewlist = list(mytuple)
# mewlist.append('Dev')
# newtuple = tuple(mewlist)
# print(newtuple)

# list compression
multiples = [x*5 for x in range(1, 11)]
print(multiples)
