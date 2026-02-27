# Stage 1: Basic Calculator
def basic_calculator():
    # Taking inputs from the user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operator = input("Enter operator (+, -, *, /): ")

    # Logic using if-elif-else statements
    if operator == '+':
        result = num1 + num2
        print(f"Result = {result}")
        
    elif operator == '-':
        result = num1 - num2
        print(f"Result = {result}")
        
    elif operator == '*':
        result = num1 * num2
        print(f"Result = {result}")
        
    elif operator == '/':
        # Handling division by zero constraint
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"Result = {result}")
            
    else:
        print("Invalid operator. Please use +, -, *, or /.")

# Run the program
basic_calculator()

