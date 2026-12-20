import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cur = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{usuario}' AND password = '{senha}'"
    cur.execute(query)
    return cur.fetchone() is not None