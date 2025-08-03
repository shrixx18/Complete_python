# lamda function = a small function for a one time use. They take
#                   They take any number of arguments , but have only 1
#                   expression helps keep the namespace clean and is useful
#                   with higher order functions 'sort()', 'map()', 'filter()'

# double = lambda x: x * 2
def double(x): return x * 2

# add = lambda x, y: x + y

# due to autopep8 extenion when the python file is saved the lambda function is converted into
# normal function


def add(x, y): return x + y


print(double(4))


def full_name(fname, lname): return f" hello Mr. {fname} {lname}"


print(full_name("dave", "George"))
