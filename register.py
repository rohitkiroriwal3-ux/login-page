import os

FILE = "users.txt"

def load_users():
    users = {}
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            for line in f:
                username, password = line.strip().split("|")
                users[username] = password
    return users

def register_user():
    users = load_users()
    print("\n--- Register ---")

    username = input("Enter username: ")

    if username in users:
        print("❌ Username already exists")
        return

    password = input("Enter password: ")

    with open(FILE, "a") as f:
        f.write(f"{username}|{password}\n")

    print("✅ Registration successful")
