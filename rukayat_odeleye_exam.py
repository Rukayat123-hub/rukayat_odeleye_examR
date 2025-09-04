# question 1
import math

def add (a, b):
    return (a+b)

def substrsct (a, b):
    return (a-b)

def multiply (a, b):
    return (a+b)
def divide (a,b):
    
    if b != 0: 
        return(a/b)
    else:
        return("erro division by zero")



# question 2
while True:

    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Goodbye!")
        break       # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")

# question 3
while True:
    age = input("Enter your age (or type exit to quit): ")
    if age == "exit":
        print("Goodbye!")
        break
    
    try:
        if age >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
    except:
        print("Invalid input")