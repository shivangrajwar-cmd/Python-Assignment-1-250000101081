# Q26: Accept a number as a string and convert it into an integer
def main():
    raw = input("Enter a number: ")
    try:
        number = int(raw)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return
    print("Converted integer:", number)
    print("Data type:", type(number))


if __name__ == "__main__":
    main()
