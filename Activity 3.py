def add(a, b):
    return(a+b)
def subtract(a, b):
    return(a-b)
def multiply(a, b):
    return(a*b)
def divide(a, b):
    return(a/b)
print("What would you like to choose: \n 1=subtract \n 2=add \n 3=divide \n 4=multiply")
op=int(input("What operation would you like to do?"))
num1=int(input("Please enter the first value: "))
num2=int(input("Please enter the second value: "))

if op==1:
    print(subtract(num1, num2))
elif op==2:
    print(add(num1, num2))
elif op==3:
    print(divide(num1, num2))
elif op==4:
    print(multiply(num1, num2))  
else:
    print("Invalid input")  
    