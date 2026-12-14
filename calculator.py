def add(x: float, y: float) -> float:
    return x + y


def subtract(x: float, y: float) -> float:
    return x - y


def multiply(x: float, y: float) -> float:
    return x * y


def divide(x: float, y: float) -> float:
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return x / y


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def main() -> None:
    print("Simple Python Calculator (+, -, *, /)")
    while True:
        try:
            num1 = float(input("Enter first number: "))
            op = input("Enter operator (+, -, *, /): ").strip()
            num2 = float(input("Enter second number: "))

            if op not in OPERATIONS:
                print(f"'{op}' is not a valid operator.")
            else:
                result = OPERATIONS[op](num1, num2)
                print(f"Result: {num1} {op} {num2} = {round(result, 6)}")
        except ValueError:
            print("Invalid number input. Please enter valid numeric values.")
        except ZeroDivisionError as err:
            print(err)

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
