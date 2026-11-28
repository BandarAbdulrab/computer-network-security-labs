import sqlite3

db = sqlite3.connect("kampus.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mahasiswa (
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT
)
""")

cursor.execute("DELETE FROM mahasiswa")

data = [
    ("admin", "admin123"),
    ("budi", "budi123"),
    ("siti", "siti123")
]

cursor.executemany("""
INSERT INTO mahasiswa (username, password)
VALUES (?, ?)
""", data)

db.commit()
db.close()

print("Database created successfully!")