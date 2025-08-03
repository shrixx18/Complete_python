def group_items(lst):
    my_dict = {}
    for index, item in enumerate(lst):
        if item in my_dict:
            my_dict[item].append(index)
        else:
            my_dict[item] = [index]
    return my_dict
