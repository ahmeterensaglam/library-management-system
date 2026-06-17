# database.py
import sqlite3
import os

DB_NAME = "library.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON") # Yabancı anahtar kısıtlamalarını her bağlantıda aktif et
    return conn

def init_db():
    if not os.path.exists(DB_NAME):
        with get_connection() as conn:
            with open("schema.sql", "r", encoding="utf-8") as f:
                conn.executescript(f.read())
        print("Veritabanı ve tablolar başarıyla oluşturuldu.")
    else:
        print("Veritabanı zaten mevcut.")

if __name__ == "__main__":
    init_db()