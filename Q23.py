# Q23: Convert an integer into a float
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter an integer: ")
    converted = float(number)
    print("Float value:", converted)
    print("Data type:", type(converted))


if __name__ == "__main__":
    main()
