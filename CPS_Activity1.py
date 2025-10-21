#Basic Calculator
def add(x,y):   #Addition
    return x + y
def subtract(x,y):  #Subtraction
    return x - y
def multiply(x,y):  #Multiplication
    return x * y
def divide(x,y):    #Divition
    if y == 0:
        return"Error!"  #if input is 0 == error
    return x/y

def calculator():   #def for setting its inside
    print("Select Operation")
    print("1. add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

calculator()

try:
    choice = eval(input("Enter Choice(1,2,3,4): "))
except ValueError:
    print("Invalid Input. Please enter numeric output")
    exit()

if choice in (1,2,3,4):
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid Input. Please enter numeric output") 
        exit()
        
    if choice == 1:
        print("Result: ",add(num1, num2))
    elif choice == 2:
        print("Result: ",subtract(num1, num2))
    elif choice == 3:
        print("Result: ",multiply(num1, num2))
    elif choice == 4:
        print("Result: ",divide(num1, num2))
else:
    print("Invalid Output")
