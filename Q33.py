# Q33: List containing different data types
def main():
    values = [1, 2.5, "Python", True, 3 + 4j]
    print("List:", values)
    for item in values:
        print(item, type(item))


if __name__ == "__main__":
    main()
