my_list = ['apple', 'banana', 'cherry', 'banana', 'apple']
my_dict = {}
for index, item in enumerate(my_list):
    print(f"Index: {index}, Value: {item}")
    if item in my_dict:
        my_dict[item].append(index)
    else:
        my_dict[item] = [index]
print(my_dict)
