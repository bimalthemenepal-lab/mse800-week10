def dashboard(user):
    while True:
        print("\n--- User Dashboard ---")
        print(f"Welcome, {user[1]}")
        print(f"Full Name: {user[1]}")
        print(f"Date of Birth: {user[2]}")
        print(f"Email: {user[3]}")

        print("\n1. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Logged out successfully.")
            break
        else:
            print("Invalid choice.")