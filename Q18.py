# Q18: Volume of a cube and a cuboid
def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    side = read_number("Enter side of cube: ")
    cube_volume = side ** 3
    length = read_number("Enter length of cuboid: ")
    breadth = read_number("Enter breadth of cuboid: ")
    height = read_number("Enter height of cuboid: ")
    cuboid_volume = length * breadth * height
    print("Volume of cube =", cube_volume)
    print("Volume of cuboid =", cuboid_volume)


if __name__ == "__main__":
    main()
