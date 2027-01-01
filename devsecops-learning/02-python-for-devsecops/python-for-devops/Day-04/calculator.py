def addition(num1, num2):
    return num1 + num2

def subtraction(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def division(num1, num2):
    if num2 == 0:
        return "Error: Division By Zero Not Allowed."
    return num1 / num2

def run_menu():
    while True:
        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiply")
        print("4. Division")
        print("5. Exit")

        try:
            choice = int(input("Enter Your Choice: "))
        except ValueError:
            print("Invalid input. Please enter a number (1-5).")
            continue

        match choice:
            case 1 | 2 | 3 | 4:
                try:
                    a = float(input("Enter first number: "))
                    b = float(input("Enter second number: "))
                except ValueError:
                    print("Invalid number. Please try again.")
                    continue

                match choice:
                    case 1:
                        print("Addition:", addition(a, b))
                    case 2:
                        print("Subtraction:", subtraction(a, b))
                    case 3:
                        print("Multiply:", multiply(a, b))
                    case 4:
                        print("Division:", division(a, b))
            case 5:
                print("Thank You, Goodbye!")
                break
            case _:
                print("Invalid Choice. Enter a Valid Choice (1-5).")

# Ensures the menu only runs when calculator.py is executed directly
if __name__ == "__main__":
    run_menu()