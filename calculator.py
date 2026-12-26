"""A simple command-line calculator."""


def calculate(first: float, operator: str, second: float) -> float:
    """Return the result of a basic arithmetic operation."""
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    raise ValueError("Choose one of: +, -, *, /")


def main() -> None:
    print("Simple Calculator (type q to quit)")

    while True:
        try:
            first_text = input("First number: ").strip()
            if first_text.lower() == "q":
                break
            first = float(first_text)

            operator = input("Operation (+, -, *, /): ").strip()
            if operator.lower() == "q":
                break

            second_text = input("Second number: ").strip()
            if second_text.lower() == "q":
                break
            second = float(second_text)

            result = calculate(first, operator, second)
            print(f"Result: {result:g}\n")
        except ValueError as error:
            print(f"Invalid input: {error}\n")
        except ZeroDivisionError as error:
            print(f"Error: {error}\n")

    print("Goodbye!")


if __name__ == "__main__":
    main()
