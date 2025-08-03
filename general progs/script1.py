# scope resolution = local -> enclosed -> global -> built-in

# if __name__ == __main__: (This script can be imported OR run standalone)
#                          Functions and classes in this module can be resued
#                          without the main block of code executing

def fav_food(food):
    print(f"Your fav foof is {food}")


def main():
    print("This is script1")
    fav_food("Daal Bati")


if __name__ == '__main__':
    main()
