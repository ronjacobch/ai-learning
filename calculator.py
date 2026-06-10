# ==============================================================================
# SIMPLE CALCULATOR PROGRAM IN PYTHON
# ==============================================================================
# This program performs basic arithmetic operations: add, subtract, multiply, and divide.
# Every line of code has a detailed explanation above it so that someone who
# has never programmed before can understand exactly what is happening and why!

# A "while" loop is used to repeat a block of code. Setting the condition to "True"
# makes the loop run forever. This lets the user perform multiple calculations
# without having to restart the program every single time.
while True:

    # The "print()" function displays text on the screen.
    # Here, we print an empty line to create vertical space and make the screen look clean.
    print()

    # We display a welcoming header line so the user knows the calculator has started.
    print("=== Welcome to the Simple Calculator! ===")

    # We use "input()" to ask the user to type something.
    # The text they type will be stored in a temporary box called "first_input".
    first_input = input("Please enter the first number: ")

    # We use a "try" block. This tells Python to attempt the next steps, but be
    # prepared to catch any errors instead of crashing the program if something goes wrong.
    try:

        # We take the text stored in "first_input" and convert it to a decimal number.
        # "float()" converts text to a decimal number so we can perform math on it.
        # We store this converted number in a container (variable) named "number1".
        number1 = float(first_input)

    # If the user types letters or symbols instead of a number, the "float()" conversion
    # fails and generates a "ValueError". We catch that specific error here.
    except ValueError:

        # We print a friendly error message explaining what they did wrong.
        print("Error: That is not a valid number! Please enter numbers only (like 12 or 5.5).")

        # "continue" tells Python to skip all the rest of the code in this loop
        # and jump directly back to the very start of the loop so the user can try again.
        continue

    # We print a message instructing the user to choose one of the mathematical operations.
    print("Please choose an operation from the options below:")

    # We display the "+" symbol and explain that it is used for Addition.
    print("  +  for Addition")

    # We display the "-" symbol and explain that it is used for Subtraction.
    print("  -  for Subtraction")

    # We display the "*" symbol and explain that it is used for Multiplication.
    print("  *  for Multiplication")

    # We display the "/" symbol and explain that it is used for Division.
    print("  /  for Division")

    # We use "input()" to let the user type in their choice of symbol (+, -, *, or /).
    # We store their choice in a container (variable) named "operation".
    operation = input("Enter your choice (+, -, *, or /): ")

    # We check if the symbol they typed is NOT one of our four allowed operations.
    # "not in" checks if their choice is missing from our list of valid options.
    if operation not in ['+', '-', '*', '/']:

        # We print an error message informing them that the chosen symbol was invalid.
        print("Error: That is not a valid operation! Please choose +, -, *, or /.")

        # We skip the rest of the code in the loop and jump back to the start to try again.
        continue

    # We use "input()" to ask the user to type in the second number.
    # We store their text in a temporary box called "second_input".
    second_input = input("Please enter the second number: ")

    # We start another "try" block to handle the second number, just like we did with the first.
    try:

        # We convert the text stored in "second_input" to a decimal number using "float()".
        # We store the resulting decimal number in a container (variable) named "number2".
        number2 = float(second_input)

    # We catch the "ValueError" if the user typed letters instead of numbers.
    except ValueError:

        # We print a friendly error message telling them they must type a number.
        print("Error: That is not a valid number! Please enter numbers only (like 12 or 5.5).")

        # We jump back to the very beginning of the loop so they can start over.
        continue

    # We check if the user selected division ("/") and set the second number to "0".
    # Mathematically, division by zero is impossible, and computers will crash if they try it.
    if operation == '/' and number2 == 0:

        # We print a friendly error message explaining why division by zero cannot be performed.
        print("Error: Cannot divide by zero! Please try a calculation with a non-zero second number.")

        # We skip the rest of the code and jump back to the beginning of the loop.
        continue

    # We check if the chosen operation is the addition symbol "+".
    if operation == '+':

        # We add number1 and number2 together and store the answer in a variable named "result".
        result = number1 + number2

        # We display the final equation and its result to the user.
        print(f"Result: {number1} + {number2} = {result}")

    # We check if the chosen operation is the subtraction symbol "-".
    elif operation == '-':

        # We subtract number2 from number1 and store the answer in a variable named "result".
        result = number1 - number2

        # We display the final equation and its result to the user.
        print(f"Result: {number1} - {number2} = {result}")

    # We check if the chosen operation is the multiplication symbol "*".
    elif operation == '*':

        # We multiply number1 and number2 together and store the answer in a variable named "result".
        result = number1 * number2

        # We display the final equation and its result to the user.
        print(f"Result: {number1} * {number2} = {result}")

    # We check if the chosen operation is the division symbol "/".
    elif operation == '/':

        # We divide number1 by number2 and store the answer in a variable named "result".
        result = number1 / number2

        # We display the final equation and its result to the user.
        print(f"Result: {number1} / {number2} = {result}")

    # We ask the user if they want to do another calculation or quit.
    # ".lower()" converts whatever they type to lowercase so that "QUIT", "Quit", or "quit" all work.
    # We store their choice in a variable named "user_choice".
    user_choice = input("Do you want to do another calculation? (Type 'quit' to exit, or anything else to continue): ").lower()

    # We check if the user typed the word "quit".
    if user_choice == 'quit':

        # We print a friendly goodbye message on the screen.
        print("Thank you for using the Simple Calculator! Goodbye!")

        # The "break" statement tells Python to stop the "while" loop immediately.
        # This exits the loop, causing the program to finish and close.
        break
