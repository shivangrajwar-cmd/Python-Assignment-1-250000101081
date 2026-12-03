# Q35: Tuple containing different data types
def main():
    values = (100, 3.14, "text", False)
    print("Tuple:", values)
    for item in values:
        print(item, type(item))


if __name__ == "__main__":
    main()
