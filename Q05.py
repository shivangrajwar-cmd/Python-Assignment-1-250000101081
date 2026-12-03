# Q05: Valid and invalid Python identifiers
def main():
    # Valid identifiers
    name = "Shivang"
    _count = 10
    roll_no = 34
    RollNo2 = 250000101081
    print("Valid identifiers:", name, _count, roll_no, RollNo2)
    # Invalid identifiers (kept as comments, they cause syntax errors):
    # 2name = "x"      -> cannot start with a digit
    # my-name = "y"    -> hyphen is not allowed
    # class = 1        -> keyword cannot be used
    # first name = "z" -> space is not allowed
    print("Invalid identifiers are shown as comments.")


if __name__ == "__main__":
    main()
