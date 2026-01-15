import os
import sqlite3
class DatabaseManager:
    CREATE_CMD = '''CREATE TABLE IF NOT EXISTS Tabela(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) UNIQUE,
                    score INTEGER'''
    INSERT_CMD = '''INSERT INTO Tabela(name, score)
                    VALUES (?, ?)'''
    SELECT_BY_NAME_CMD = '''SELECT * FROM Tabela WHERE name = ?'''
    UPDATE_CMD = '''UPDATE Tabela SET score = ? WHERE name = ?'''
    COUNT_CMD = '''SELECT COUNT(*) FROM Tabela WHERE name = ?'''

    CURRENT_PATH = os.path.dirname(os.path.abspath(__file__))
    DATABASE_PATH = os.path.join(CURRENT_PATH, 'Tabela.db')


    def __init__(self):
        with sqlite3.connect(self.DATABASE_PATH) as db:
            cursor = db.cursor()
            cursor.execute(self.CREATE_CMD)
            cursor.close()
    def insert(self, name):
        with sqlite3.connect(self.DATABASE_PATH) as db:
            cursor = db.cursor()
            cursor.execute(self.INSERT_CMD, (name,0))
            cursor.close()
    def select_by_name(self,name):
        with sqlite3.connect(self.DATABASE_PATH) as db:
            cursor = db.cursor()
            cursor.execute(self.SELECT_BY_NAME_CMD, (name,))
            row = cursor.fetchone() #un tuplu
            cursor.close()
            return row
    def exists(self, name) -> bool:
        with sqlite3.connect(self.DATABASE_PATH) as db:
            cursor = db.cursor()
            cursor.execute(self.COUNT_CMD, (name,))
            contor = int((cursor.fetchone())[0])
            cursor.close()
            if(contor > 0):
                return True
            return False
    def inc_score(self, name):
        with sqlite3.connect(self.DATABASE_PATH) as db:
            cursor = db.cursor()
            actual = self.SELECT_BY_NAME_CMD(name)
            cursor.execute(self.UPDATE_CMD, (name,int(actual[1])+1))
            cursor.close()
    def get_score(self, name):
        score = (self.select_by_name(name))[1]
        return int(score)
