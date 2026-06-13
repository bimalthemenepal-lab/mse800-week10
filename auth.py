from database import connect_db

def signup():
    print("\n--- Signup ---")

    full_name = input("Enter full name: ")
    dob = input("Enter date of birth (DD/MM/YYYY): ")
    email = input("Enter email: ")
    password = input("Enter password: ")
    confirm_password = input("Confirm password: ")

    if password != confirm_password:
        print("Passwords do not match.")
        return

    if len(password) < 6:
        print("Password must be at least 6 characters.")
        return
    

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (full_name, dob, email, password)
            VALUES (?, ?, ?, ?)
        """, (full_name, dob, email, password))

        conn.commit()
        print("Signup successful!")

    except:
        print("Email already exists. Please use another email.")

    conn.close()


def login():
    print("\n--- Login ---")

    email = input("Enter email: ")
    password = input("Enter password: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users WHERE email = ? AND password = ?
    """, (email, password))

    user = cursor.fetchone()
    conn.close()

    if user:
        print("Login successful!")
        return user
    else:
        print("Invalid email or password.")
        return None


def forgot_password():
    print("\n--- Forgot Password ---")

    email = input("Enter your registered email: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()

    if user:
        new_password = input("Enter new password: ")

        if len(new_password) < 6:
            print("Password must be at least 6 characters.")
            conn.close()
            return

        cursor.execute("""
            UPDATE users SET password = ? WHERE email = ?
        """, (new_password, email))

        conn.commit()
        print("Password reset successful!")

    else:
        print("Email not found.")

    conn.close()