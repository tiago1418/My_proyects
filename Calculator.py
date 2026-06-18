print("Hello, what is your name?")
input_name = input()

print("Hello", input_name, "in what i can help you")
input_help = input()

if input_help == "sum":
    print("Please enter the first number")
    first_number = float(input())
    print("Please enter the second number")
    second_number = float(input())
    sum_result = first_number + second_number
    print("The sum of", first_number, "and", second_number, "is", sum_result)
    
elif input_help == "rest":
    print("Please enter the first number")
    first_number = float(input())
    print("Please enter the second number")
    second_number = float(input())
    subtract_result = first_number - second_number
    print("The subtraction of", first_number, "and", second_number, "is", subtract_result)
    
elif input_help == "multiply":
    print("Please enter the first number")
    first_number = float(input())
    print("Please enter the second number")
    second_number = float(input())
    multiply_result = first_number * second_number
    print("The multiplication of", first_number, "and", second_number, "is", multiply_result)
    
elif input_help == "divide":
    print("Please enter the first number")
    first_number = float(input())
    print("Please enter the second number")
    second_number = float(input())
    divide_result = first_number / second_number
    print("The division of", first_number, "and", second_number, "is", divide_result)
    
else:
    print("Sorry, I can't help you with that, Im just a simple calculator.")