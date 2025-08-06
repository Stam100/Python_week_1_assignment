num_1 = float(input("Enter the first value:"))
num_2 = float(input("Enter the second value:"))
operation = input("Enter operation i.e. +,-,/ or *")

if operation == "+":
    result = num_1 + num_2
    print (result)

elif operation == "-":
    result = num_1 - num_2
    print(result)

elif operation == "*":
    result = num_1 * num_2
    print(result)

elif operation == "/":
    if num_2 != 0:
        result = num_1 / num_2
        print(result)
    else: print("Syntax error. Cannot divide by zero.")

else: 
    print ("Error. Please choose +,-,/ or *.")