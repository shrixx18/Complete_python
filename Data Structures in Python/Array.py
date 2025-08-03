expense = [2200, 2350, 2600, 2130, 2190]
# In Feb, how many dollars you spent extra compare to January?

Feb_extra = expense[1]-expense[0]
print(Feb_extra)
# Find out your total expense in first quarter (first three months) of the year.
exp_firstQuarter = 0
for i in range(3):
    exp_firstQuarter += expense[i]
print(exp_firstQuarter)
# 3. Find out if you spent exactly 2000 dollars in any month
v = 2000
print(v in expense)

# 4. June month just finished and your expense is 1980 dollar. Add this item to our monthly expense list
expense.append(1980)
print(expense)
# You returned an item that you bought in a month of April and
# got a refund of 200$. Make a correction to your monthly expense list
# based on this

expense[3] += 200
print(expense)

# following are list methods
# append(): Adds an element to the end of the list.
# copy(): Returns a shallow copy of the list.
# clear(): Removes all elements from the list.
# count(): Returns the number of times a specified element appears in the list.
# extend(): Adds elements from another list to the end of the current list.
# index(): Returns the index of the first occurrence of a specified element.
# insert(): Inserts an element at a specified position.
# pop(): Removes and returns the element at the specified position (or the last element if no index is specified).
# remove(): Removes the first occurrence of a specified element.
# reverse(): Reverses the order of the elements in the list.
# sort(): Sorts the list in ascending order (by default).
