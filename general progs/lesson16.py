# dictionary

capitals = {"India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"
            }
# if capitals.get("India"):
#     print("The Capital exists")
# else:
#     print("not in capitals !")

capitals.update({"Germany": "Berlin"})
print(capitals)
capitals.update({"India": "Indore"})
print(capitals)
# capitals.pop("China")
# print(capitals)
# capitals.popitem()
# print(capitals)


keys = capitals.keys()
for key in capitals.keys():
    print(key)

for key, value in capitals.items():
    print(f"{key} - {value}")
