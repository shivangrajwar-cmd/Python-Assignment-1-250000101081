# Q14: Simple interest
def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    principal = read_number("Enter principal amount: ")
    rate = read_number("Enter rate of interest: ")
    time = read_number("Enter time (years): ")
    interest = (principal * rate * time) / 100
    print("Simple Interest =", interest)


if __name__ == "__main__":
    main()
