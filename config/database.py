import sqlite3

class DatabaseConnection:
    _instance = None

    def __new__(cls, db_name='dados.db'):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
            cls._instance.db_name = db_name
            cls._instance.connection = sqlite3.connect(cls._instance.db_name)
        return cls._instance

    def get_connection(self):
        return self.connection
