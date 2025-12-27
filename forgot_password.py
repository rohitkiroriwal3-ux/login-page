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

def save_users(users):
    with open(FILE, "w") as f:
        for username, password in users.items():
            f.write(f"{username}|{password}\n")

def forgot_password():
    users = load_users()
    print("\n--- Forgot Password ---")

    username = input("Enter your username: ")

    if username not in users:
        print("❌ Username not found")
        return

    new_password = input("Enter new password: ")
    users[username] = new_password
    save_users(users)

    print("✅ Password reset successful")
