import json


def get_number(prompt):
    """یک عدد صحیح از کاربر بگیرد و تا وقتی معتبر نبود دوباره بپرسد."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


def get_users():
    """چند کاربر از کاربر بگیرد تا وقتی 'done' وارد شود."""
    users = []

    while True:
        name = input("Enter name (or 'done' to finish): ")
        if name == "done":
            break

        age = get_number("Enter age: ")
        user = {"name": name, "age": age}
        users.append(user)
        print(f"User '{name}' added.")

    return users


def save_users(users, filename="users.json"):
    """لیست کاربران را در فایل JSON ذخیره کند."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(users)} users to {filename}")


def load_users(filename="users.json"):
    """کاربران را از فایل JSON بخواند."""
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def show_users(users):
    """کاربران را چاپ کند."""
    print("\nSaved users:")
    for user in users:
        print(f"- {user['name']} is {user['age']} years old.")


# برنامه اصلی
users = get_users()
save_users(users)
loaded = load_users()
show_users(loaded)