import sqlite3

db = sqlite3.connect("kampus.db")
cursor = db.cursor()

print("=== STUDENT LOGIN (VULNERABLE) ===")
username = input("Username: ")
password = input("Password: ")

# VULNERABLE: Direct string concatenation into SQL query
query = f"SELECT * FROM mahasiswa WHERE username = '{username}' AND password = '{password}'"

print("\nSQL Query:")
print(query)

cursor.execute(query)
result = cursor.fetchone()

if result:
    print("\nLOGIN SUCCESSFUL!")
    print("Welcome,", result[1])
else:
    print("\nLOGIN FAILED!")

db.close()