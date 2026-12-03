# Q42: id() function for different variables
def main():
    a = 10
    b = 10
    c = 20
    print("id(a) =", id(a))
    print("id(b) =", id(b))
    print("id(c) =", id(c))
    print("a and b refer to the same object:", id(a) == id(b))


if __name__ == "__main__":
    main()
