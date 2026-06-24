def calcify():
    print("Welcome to Calcify")
    print("Supports: Addition(+), Subraction(-), Multipliciation(*), Division(*)")
    print("Type 'Exit' to Quit.\n")

    while True:
        expression = input("Please enter your expression: ")
        if expression.lower() == "exit":
            print("Exiting...")
            break

        try:
            allowed = '0123456789+-*/.()'

            if all(char in allowed for char in expression):
                result = eval(expression)
                print(f'Result:{result}')

            else:
                print("Invalid Input")

        except ZeroDivisionError:
            print('Error: Division by zero')

        except Exception as e:
            print('Error: Invalid Expression')
calcify()