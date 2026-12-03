# Q24: Convert a float into an integer
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a floating-point number: ")
    converted = int(number)
    print("Integer value:", converted)
    print("Data type:", type(converted))


if __name__ == "__main__":
    main()
