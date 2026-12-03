# Q16: Convert Celsius to Fahrenheit
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    celsius = read_number("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9 / 5) + 32
    print("Temperature in Fahrenheit =", fahrenheit)


if __name__ == "__main__":
    main()
