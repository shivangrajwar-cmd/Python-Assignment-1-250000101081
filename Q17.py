# Q17: Convert kilometres to metres and centimetres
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
    km = read_number("Enter distance in kilometres: ")
    metres = km * 1000
    centimetres = km * 100000
    print("Distance in metres =", metres)
    print("Distance in centimetres =", centimetres)


if __name__ == "__main__":
    main()
