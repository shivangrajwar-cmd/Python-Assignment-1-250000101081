# Q36: Dictionary of student details
def main():
    student = {"roll_number": 250000101081, "name": "Shivang Rajwar", "marks": 88.5}
    print("Student details:", student)
    for key, value in student.items():
        print(key, ":", value)


if __name__ == "__main__":
    main()
