import math

while True:
    operator=(input("Enter a operator(+,-,x,/,sqrt,power)"))


    if operator=="sqrt":
        num=(float(input("Enter a number:\n")))
        if num < 0:
            print("Cannot find square root of a negative number.")
        else:
            print(f"The sqrt of {num} is", math.sqrt(num))
        
    elif operator=="power":
        base = float(input("Enter base: "))
        exponent = float(input("Enter exponent: "))
        print(f"{base}^{exponent} = {base ** exponent}")
    elif operator=="+":
        num1=(float(input("Enter the 1st no:\n")))
        num2=(float(input("Enter the 2nd no:\n")))
        print(f"The sum of {num1} and {num2} is",num1+ num2)
    elif operator=="-":
        num1=(float(input("Enter the 1st no:\n")))
        num2=(float(input("Enter the 2nd no:\n")))
        print(f"The difference betwween {num1} and {num2} is",num1 - num2)
    elif operator=="x":
        num1=(float(input("Enter the 1st no:\n")))
        num2=(float(input("Enter the 2nd no:\n")))
        print(f"The product of {num1} and {num2} is",num1 * num2)
    elif operator=="/":
        num1=(float(input("Enter the 1st no:\n")))
        num2=(float(input("Enter the 2nd no:\n")))
        
        if num2 ==0:
            print("Cannot perform actions with 0")
        else:
            print(f"The quotient of {num1} and {num2} is",num1 / num2)


    else :
        print("Invalid Operator")


    again=input("Calculate Again? (y/n):\n")
    if again.lower() != 'y':
        break
