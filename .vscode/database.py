import sqlite3
import datetime 

class Database:
    def __init__(self):
        self.con = sqlite3.connect('users.db')
        self.cur = self.con.cursor()


    def create_table(self):
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS students(
                         id INTEGER PRIMARY KEY AUTOINCREMENT,
                         user_id VARCHAR(20),
                         phone VARCHAR(20),
                         full_name VARCHAR(250)
                         );""")
    def get_students(self):
        return self.cur.execute("SELECT * FROM students").fetchall()
    
    def add_user(self, user_id, phone, full_name):
        self.cur.execute("""INSERT INTO students (user_id, phone, full_name)
                         VALUES (?, ?, ?)""", (user_id, phone, full_name))
        self.con.commit()

    def check_user(self, user_id):
        return self.cur.execute("SELECT * FROM students WHERE user_id=?", (user_id,)).fetchone()

    