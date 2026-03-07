import math
def circumference():
    user_choice=input("Would you like to enter the radius or the diameter to calculate the circumference: ").lower()
    if user_choice=="diameter":
        diameter=int(input("Please enter the diameter of the circle: "))
        circumference1=(diameter*math.pi)
        print("The circumference of the circle is",circumference1)
    else:
        radius=int(input("Please enter the radius of the circle: "))
        circumference2=(radius*math.pi*2)
        print("The circumference of the circle is",circumference2)

circumference()
