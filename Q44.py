# Q44: Accept two numbers and display their sum
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Sum =", a + b)


if __name__ == "__main__":
    main()
