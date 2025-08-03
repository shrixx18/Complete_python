# veg = ["brocli", "spinach", "bhindi", "turai"]
# fru = ["aam", "seb", "anaanaas", "papeeta"]
# spi = ["mirchi", "methii", "dhaniya", "heeng"]
# gro = [veg, fru, spi]
# for item in gro:
#     for food in item:
#         print(food, end=' ')
#     print()


num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7, 8, 9),
           (0, '*', '#'))

for sim in num_pad:
    for d in sim:
        print(d, end=' ')
    print()
