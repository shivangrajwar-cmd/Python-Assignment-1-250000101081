# Q09: Swap two variables using a temporary variable
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")
    print("Before swap: a =", a, "b =", b)
    temp = a
    a = b
    b = temp
    print("After swap: a =", a, "b =", b)


if __name__ == "__main__":
    main()
