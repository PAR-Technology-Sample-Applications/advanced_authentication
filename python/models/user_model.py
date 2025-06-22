import sqlite3

class UserDB:
    def __init__(self, db_file_name):
        self.conn = sqlite3.connect(db_file_name)
        self.cursor = self.conn.cursor()

    def create_user(self, name, punchh_business_name, email, phone):
        try:
            self.cursor.execute('''SELECT id FROM punchh_businesses WHERE name=?
                                ''', (punchh_business_name,))
            result = self.cursor.fetchone()
            if result and len(result) ==1:
                punchh_business_id = result[0]
            else:
                return {"status": "failed", "error_message": f"There is no business named: {punchh_business_name}"}

            self.cursor.execute('''
                INSERT INTO users (name, punchh_business_id, email, phone)
                VALUES (?, ?, ?, ?)
            ''', (name, punchh_business_id, email, phone))
            self.conn.commit()
            return {"status": "success", "message": "user created successfully"}
        except sqlite3.IntegrityError as e:
            return {"status": "failed", "error_message": str(e)}

    def list_users(self, query=None):
        try:
            if query is None:
                self.cursor.execute("""SELECT users.id, users.name, pb.name, users.email, users.phone
                                        FROM users 
                                            INNER JOIN punchh_businesses AS pb
                                            ON users.punchh_business_id=pb.id
                                        
                                    """)
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
            else:
                dbquery = """SELECT users.id, users.name, pb.name, users.email, users.phone
                                FROM users 
                                    INNER JOIN punchh_businesses AS pb
                                        ON users.punchh_business_id=pb.id
                                WHERE users.name LIKE ? OR users.email LIKE ? OR users.phone LIKE ?
                                    """
                query_parameter = f"%{query}%"
                self.cursor.execute(dbquery, (query_parameter, query_parameter, query_parameter))
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
        except Exception as e:
            return {"status": "failed", "error_message": str(e)}


    """
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        punchh_business_id INTEGER NOT NULL,
        name        TEXT NOT NULL,
        device_id   TEXT, 
        email       TEXT,
        password    TEXT, 
        phone       TEXT, 
        access_token    TEXT, 
        refresh_token   TEXT, 
        id_token        TEXT,
    """


    def show_user(self, name):
        try:
            self.cursor.execute("""SELECT users.id, users.name, pb.name, users.device_id, users.email, users.password, users.phone, users.access_token, users.refresh_token, users.id_token 
                                  FROM users INNER JOIN punchh_businesses AS pb ON users.punchh_business_id=pb.id
                                 WHERE users.name = ? 
                                

                                """, (name,))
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
