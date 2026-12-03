# Q28: Demonstrate abs(), round() and pow()
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    number = read_number("Enter a number: ")
    print("abs({}) = {}".format(number, abs(number)))
    print("round({}) = {}".format(number, round(number)))
    print("pow({}, 2) = {}".format(number, pow(number, 2)))


if __name__ == "__main__":
    main()
