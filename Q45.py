# Q45: Area of a rectangle from user input
def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    length = read_number("Enter length: ")
    breadth = read_number("Enter breadth: ")
    print("Area =", length * breadth)


if __name__ == "__main__":
    main()
