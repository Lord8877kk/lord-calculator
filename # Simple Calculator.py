try :
    num1=float(input("Please enter the first number : "))
except ValueError :
    print ("The first value is invalid !")
    exit ()
operation = (input("Please enter the operation (+ - * /) : "))
try :
    num2=float (input("Please enter the second number : "))
except ValueError :
    print ("The second number is invalid !")
    exit ()
if operation == '+' :
    print ("Result = ",num1+num2)
elif operation == '-' :
    print ("Result = ",num1-num2)
elif operation == '*' :
    print ("Result = ",num1*num2)
elif operation == '/' :
    if num2 == 0:
     print("The denominator can't be Zero")
    else :
     print("Result =",num1/num2)
else :
    print ("Operation is invalid")
    exit ()