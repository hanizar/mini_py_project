def read_file():
    filename = input("Enter filename: ")
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print(f"File '{filename}' not found!")
    except Exception as e:
        print(f"Something went wrong: {e}")

read_file()