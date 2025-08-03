# IN NOT IN = > memebership operator

word = "BrooomBraamAppleBeachpoop"
letter = input("Guess a word to be in string : ")

if letter in word:
    print(f"there is a {letter}")
else:
    print("Not found !")
