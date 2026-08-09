import math

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b


def calculate(num1, operator, num2):
    if operator == "+":
        return add(num1, num2)

    elif operator == "-":
        return subtract(num1, num2)

    elif operator == "*":
        return multiply(num1, num2)

    elif operator == "/":
        return divide(num1, num2)

    else:
        return "Invalid operator."


def main():
    while True:
        print("\n===== CALCULATOR =====")
        print("1) Calculate")
        print("2) Clear")
        print("3) Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            try:
                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+, -, *, /): ").strip()
                num2 = float(input("Enter second number: "))

                if operator not in ["+", "-", "*", "/"]:
                    print("Invalid operator. Please use +, -, * or /.")
                    continue

                result = calculate(num1, operator, num2)

                print("Result:", result)

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        elif choice == "2":
            print("Calculator cleared.")

        elif choice == "3":
            print("Thank you for using the calculator!")
            break

        else:
            print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
