# Q37: Dictionary of five countries and capitals
def main():
    capitals = {
        "India": "New Delhi",
        "France": "Paris",
        "Japan": "Tokyo",
        "Australia": "Canberra",
        "Canada": "Ottawa",
    }
    print("Countries and capitals:")
    for country, capital in capitals.items():
        print(country, "->", capital)


if __name__ == "__main__":
    main()
