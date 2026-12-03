# Q25: Convert an integer into a string
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    number = read_int("Enter an integer: ")
    converted = str(number)
    print("String value:", converted)
    print("Data type:", type(converted))


if __name__ == "__main__":
    main()
