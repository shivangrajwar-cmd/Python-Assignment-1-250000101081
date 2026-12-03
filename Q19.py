# Q19: Square and cube of a number
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a number: ")
    print("Square =", number ** 2)
    print("Cube =", number ** 3)


if __name__ == "__main__":
    main()
