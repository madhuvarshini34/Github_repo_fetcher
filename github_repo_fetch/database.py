import sqlite3

DB_NAME = "repos.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS repositories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            repo_name TEXT,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_repositories(username: str, repos: list[dict]):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    for repo in repos:
        cursor.execute(
            "INSERT INTO repositories (username, repo_name, created_at) VALUES (?, ?, ?)",
            (username, repo["name"], repo["created_at"])
        )
    conn.commit()
    conn.close()
