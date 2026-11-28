import sqlite3

db = sqlite3.connect("kampus.db")
cursor = db.cursor()

print("=== SECURE STUDENT LOGIN ===")
username = input("Username: ")
password = input("Password: ")

# SECURE: Parameterized query separates SQL code from user data
query = """
SELECT * FROM mahasiswa
WHERE username = ?
AND password = ?
"""

cursor.execute(query, (username, password))
result = cursor.fetchone()

if result:
    print("\nLOGIN SUCCESSFUL!")
    print("Welcome,", result[1])
else:
    print("\nLOGIN FAILED!")

db.close()