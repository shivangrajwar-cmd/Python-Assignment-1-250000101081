# Q43: Accept a student name and display a welcome message
def main():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    print("Welcome, {}!".format(name))


if __name__ == "__main__":
    main()
