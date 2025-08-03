# Decorator - A function that extends the behaviour of another function
#               w/o modifying the base function
#               pass the base function as a argument to the decorator
def add_spr(func):
    def wrapper(*args, **kwargs):
        print('Add sprinkles : ;;>')
        func(*args, **kwargs)
    return wrapper

# we need this wraper function so we can add the sprinkles only when we call icecream
# otherwise without the wrapper func as soon as we apply the decorator it executes


def add_fudge(func):
    def wrapper(*args, **kwargs):
        print("Adding fudge its tasty ⭐")
        func(*args, **kwargs)
    return wrapper


@add_fudge
@add_spr
def get_ice(flavour):
    print(f"Here is your {flavour} icecream 🍦")


get_ice("Vaniilla")
