# Q13: Area of a triangle using base and height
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
    base = read_number("Enter base: ")
    height = read_number("Enter height: ")
    area = 0.5 * base * height
    print("Area of triangle =", area)


if __name__ == "__main__":
    main()
