import sqlite3

def init_db():
    db = sqlite3.connect("kampus_exploration.db")
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            full_name TEXT NOT NULL
        )
    """)
    db.commit()
    return db

def register_student(db):
    print("\n--- STUDENT REGISTRATION ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    full_name = input("Full Name: ").strip()

    if not username or not password or not full_name:
        print("All fields are required!")
        return

    try:
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO students (username, password, full_name) VALUES (?, ?, ?)",
            (username, password, full_name)
        )
        db.commit()
        print("Registration successful!")
    except sqlite3.IntegrityError:
        print("Registration failed: Username already exists.")

def login_student(db):
    print("\n--- STUDENT LOGIN ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    cursor = db.cursor()
    cursor.execute(
        "SELECT username, full_name FROM students WHERE username = ? AND password = ?",
        (username, password)
    )
    result = cursor.fetchone()
    if result:
        print(f"LOGIN SUCCESSFUL! Welcome, {result[1]} ({result[0]})")
    else:
        print("LOGIN FAILED! Username or password does not match.")

def search_student(db):
    print("\n--- SEARCH STUDENT ---")
    username = input("Enter username to search: ").strip()

    cursor = db.cursor()
    cursor.execute(
        "SELECT id, username, full_name FROM students WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    if result:
        print(f"Found -> ID: {result[0]} | Username: {result[1]} | Full Name: {result[2]}")
    else:
        print("No student found with that username.")

def main():
    db = init_db()
    while True:
        print("\n=== SECURE STUDENT SYSTEM ===")
        print("1. Register")
        print("2. Login")
        print("3. Search Student")
        print("4. Exit")
        choice = input("Select menu (1-4): ").strip()

        if choice == "1":
            register_student(db)
        elif choice == "2":
            login_student(db)
        elif choice == "3":
            search_student(db)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")
    db.close()

if __name__ == "__main__":
    main()