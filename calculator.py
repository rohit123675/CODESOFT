def calculator():
    print("--- Welcome to the Simple Calculator! ---")

    while True:
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Oops! That wasn't a valid number. Please try again.\n")
            continue

        print("Select an operation:")
        print("  + (Add)")
        print("  - (Subtract)")
        print("  * (Multiply)")
        print("  / (Divide)")
        operation = input("Enter your choice (+, -, *, /): ")

        result = 0.0
        
        if operation == '+':
            result = num1 + num2
            print(f"\nResult: {num1} + {num2} = {result}")
            
        elif operation == '-':
            result = num1 - num2
            print(f"\nResult: {num1} - {num2} = {result}")
            
        elif operation == '*':
            result = num1 * num2
            print(f"\nResult: {num1} * {num2} = {result}")
            
        elif operation == '/':
            if num2 == 0:
                print("\nError: Cannot divide by zero. Please try again.")
            else:
                result = num1 / num2
                print(f"\nResult: {num1} / {num2} = {result}")
                
        else:
            print("\nError: That's not a valid operation. Please try again.")

        next_calculation = input("\nDo you want to perform another calculation? (yes/no): ")
        if next_calculation.lower() != 'yes':
            break

    print("--- Thank you for using the calculator! ---")


if __name__ == "__main__":
    calculator()