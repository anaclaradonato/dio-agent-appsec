import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT 1 FROM users WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        return cur.fetchone() is not None
    finally:
        conn.close()