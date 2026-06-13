from database import create_table
from auth import signup, login, forgot_password
from user import dashboard

def main():
    create_table()

    while True:
        print("\n===== Login & Signup System =====")
        print("1. Signup")
        print("2. Login")
        print("3. Forgot Password")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            signup()

        elif choice == "2":
            user = login()
            if user:
                dashboard(user)

        elif choice == "3":
            forgot_password()

        elif choice == "4":
            print("Thank you. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()