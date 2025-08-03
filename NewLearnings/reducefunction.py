# reduce(function, collection) = reduces elemnts in a collection to a single
#                                   value , for loop is better in most cases
#                                   reduce is better for a functional approach + readability

from functools import reduce

prices = [2300, 89000, 7866, 990090, 7865]
total = reduce(lambda x, y: x + y, prices)

print(f"Rs {total} in total !")
