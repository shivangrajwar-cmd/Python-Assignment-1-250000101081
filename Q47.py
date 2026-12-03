# Q47: Demonstrate list(), tuple() and dict() constructors
def main():
    numbers = list((1, 2, 3, 4))
    languages = tuple(["Python", "Java", "C"])
    details = dict([("name", "Shivang"), ("branch", "CSE")])
    print("list():", numbers)
    print("tuple():", languages)
    print("dict():", details)


if __name__ == "__main__":
    main()
