# Q20: Quotient and remainder of two numbers
def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")


def main():
    a = read_int("Enter dividend: ")
    b = read_int("Enter divisor: ")
    if b == 0:
        print("Error: division by zero is not allowed.")
        return
    quotient = a // b
    remainder = a % b
    print("Quotient =", quotient)
    print("Remainder =", remainder)


if __name__ == "__main__":
    main()
