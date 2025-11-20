import sqlite3

class Database():
    def __init__(self,database_name):
        self.connection = sqlite3.connect(database_name)
        self.cursor = sqlite3.Cursor(self.connection)
    
    def SelectAllData(self,table_name):
        query = f"SELECT * FROM {table_name}"
        result = self.cursor.execute(query)
        export_data = result.fetchall()
        return export_data
    
    def Insert_1_Column(self,table_name,column_name,column_value):
        try:
            query = f"INSERT INTO {table_name} ({column_name}) VALUES ('{column_value}');"
            self.cursor.execute(query)
            self.connection.commit()
            return True
        except:
            return False

    def Delete(self,table_name,id):
        try:
            query = f"DELETE FROM {table_name} WHERE id = {id};"
            self.cursor.execute(query)
            self.connection.commit()
            return True
        except:
            return False
    
    def Update(self,table_name,column_name,column_value,id):
        try:
            query = f"UPDATE {table_name} SET {column_name}='{column_value}' WHERE id = {id};"
            self.cursor.execute(query)
            self.connection.commit()
            return True
        except:
            return False
    
    def Update_integer_value(self,table_name,column_name,column_value,id):
        try:
            query = f"UPDATE {table_name} SET {column_name}={column_value} WHERE id = {id};"
            self.cursor.execute(query)
            self.connection.commit()
            return True
        except:
            return False
