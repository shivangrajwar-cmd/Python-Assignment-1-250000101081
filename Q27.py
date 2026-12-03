# Q27: Demonstrate int(), float() and str()
def main():
    text = "123"
    number = 45
    decimal = 3.75
    print("int('123') =", int(text))
    print("float(45) =", float(number))
    print("str(3.75) =", str(decimal))
    print("Types:", type(int(text)), type(float(number)), type(str(decimal)))


if __name__ == "__main__":
    main()
