def autumn():
    print("There is a cool breeze during autumn")

def spring():
    print("The weather is pleasant during spring")

season=input("What is the season?").lower()

if season=="spring":
    spring()
else:
    autumn()