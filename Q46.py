# Q46: Accept five subject marks and display their total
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
    total = 0.0
    for i in range(1, 6):
        total += read_number("Enter marks of subject {}: ".format(i))
    print("Total =", total)


if __name__ == "__main__":
    main()
