import sqlite3


conn = sqlite3.connect("Data.db", check_same_thread=False)
cursor = conn.cursor()




cursor.execute("""
CREATE TABLE IF NOT EXISTS Paste (
    paste_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    expiry REAL NOT NULL,
    is_password_protected TEXT NOT NULL,
    password TEXT,
    language TEXT NOT NULL,
    burn_after_read TEXT NOT NULL
)
""")


def add_entry(uid, title, content, expiry, is_password_protected, password, language, burn_after_read):
    cursor.execute("""
        INSERT INTO Paste (paste_id, title, content, expiry, is_password_protected, password, language, burn_after_read)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (uid, title, content, expiry, is_password_protected, password, language, burn_after_read))
    conn.commit()


def get_data(uid):
    cursor.execute("SELECT * FROM Paste WHERE paste_id = ?", (uid,))
    return cursor.fetchall()


def delete_entry(uid):
    cursor.execute("DELETE FROM Paste WHERE paste_id = ?", (uid,))
    conn.commit()
