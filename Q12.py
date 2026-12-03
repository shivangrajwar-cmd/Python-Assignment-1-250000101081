# Q12: Area and circumference of a circle
import math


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
    radius = read_number("Enter radius: ")
    area = math.pi * radius * radius
    circumference = 2 * math.pi * radius
    print("Area =", area)
    print("Circumference =", circumference)


if __name__ == "__main__":
    main()
