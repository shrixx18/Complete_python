def cat_hat(s):
    c_count = s.count("cat")
    h_count = s.count("hat")
    return c_count == h_count


t = cat_hat("ghatvgfdrecatyuihjkhatdfgcat")
print(t)
