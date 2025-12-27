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

def login_user():
    users = load_users()
    print("\n--- Login ---")

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print(f"✅ Welcome {username}")
        dashboard(username)
    else:
        print("❌ Invalid username or password")

def dashboard(username):
    while True:
        print(f"\n--- Dashboard ({username}) ---")
        print("1. Logout")

        choice = input("Choose option: ")

        if choice == "1":
            print("🔒 Logged out")
            break
        else:
            print("Invalid choice")
