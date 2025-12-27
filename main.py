from register import register_user
from login import login_user
from forgot_password import forgot_password

def main():
    while True:
        print("\n=== Login System ===")
        print("1. Register")
        print("2. Login")
        print("3. Forgot Password")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            forgot_password()
        elif choice == "4":
            print("Bye 👋")
            break
        else:
            print("Invalid choice")

main()
