# Function to add two numbers
def add(x,y):
    return x+y
# Function to subtract two numbers
def subtract(x,y):
    return x-y
# multiply two numbers
def multiplication(x,y):
    return x*y
# divide two numbers
def division(x,y):
   # Checking if the divisor is not zero
    if y!=0:
        print("Error!")
    else:
        return x/y
# Main calculator function
def calculator():
    # taking input from the user
    x=int(input("Enter firts number: "))
    y=int(input("Enter second number: "))
    # Asking the user to choose an operation
    choice=int(input("Enter your choice: 1.Addition , 2.subtraction , 3.multiplication , 4.division  "))
    
    # performing the selected operation
    if choice==1:    
        print(add(x,y))
    elif choice==2:
        print(subtract(x,y))
    elif choice==3:
        print(multiplication(x,y))
    else:
        print(division(x,y))
 
calculator()
    
