# Q50: Store personal details and display in a formatted manner
def main():
    name = input("Enter name: ").strip()
    roll = input("Enter roll number: ").strip()
    branch = input("Enter branch: ").strip()
    university = input("Enter university: ").strip()
    print("\n--- Personal Details ---")
    print("Name       :", name)
    print("Roll Number:", roll)
    print("Branch     :", branch)
    print("University :", university)


if __name__ == "__main__":
    main()
