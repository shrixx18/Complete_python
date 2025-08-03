# map(function, collection) = Applies a given fucntion to all items in a coollection

def c_to_f(temp):
    return (temp * 9/5) + 32


celsius_temps = [0.0, 10.0, 20.0, 30.0, 40.0, 50.0]
print(celsius_temps)

far_temps = list(map(c_to_f, celsius_temps))
# far_temps = list(map(lambda x: (x*9/5) + 32, celsius_temps))

for temp in far_temps:
    print(temp)

print(far_temps)
