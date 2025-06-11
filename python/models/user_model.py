import sqlite3

class UserDB:
    def __init__(self, db_file_name):
        self.conn = sqlite3.connect(db_file_name)
        self.cursor = self.conn.cursor()

    def create_user(self, name, platform_punchh_url):
        try:
            self.cursor.execute('''
                INSERT INTO users (name, platform_punchh_url)
                VALUES (?, ?)
            ''', (name, platform_punchh_url))
            self.conn.commit()
            return {"status": "success", "message": "user created successfully"}
        except sqlite3.IntegrityError as e:
            return {"status": "failed", "error_message": str(e)}

    def list_users(self, query=None):
        try:
            if query is None:
                self.cursor.execute('SELECT id, name, platform_punchh_url FROM users')
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
            else:
                dbquery="SELECT id, name, platform_punchh_url FROM users WHERE name like ?"
                query_parameter = f"%{query}%"
                self.cursor.execute(dbquery, (query_parameter,))
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
        except Exception as e:
            return {"status": "failed", "error_message": str(e)}


    def read_user(self, user_id):
        try:
            self.cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            result = self.cursor.fetchone()
            if result:
                return {"status": "success", "result": result}
            else:
                return {"status": "failed", "error_message": "user not found"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def update_user(self, user_id, name=None, platform_punchh_url=None):
        try:
            if name:
                self.cursor.execute('UPDATE users SET name = ? WHERE id = ?', (name, user_id))
            if platform_punchh_url:
                self.cursor.execute('UPDATE users SET platform_punchh_url = ? WHERE id = ?', (platform_punchh_url, user_id))
            self.conn.commit()
            return {"status": "success", "result": "user updated successfully"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def delete_user(self, user_id):
        try:
            self.cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            self.conn.commit()
            return {"status": "success", "result": "user deleted successfully"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def close(self):
        self.conn.close()
