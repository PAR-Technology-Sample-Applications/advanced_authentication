import sqlite3

class PunchhBusinessDB:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

    def create_punchh_business(self, name, platform_punchh_url):
        try:
            self.cursor.execute('''
                INSERT INTO punchh_businesses (name, platform_punchh_url)
                VALUES (?, ?)
            ''', (name, platform_punchh_url))
            self.conn.commit()
            return {"status": "success", "message": "punchh_business created successfully"}
        except sqlite3.IntegrityError as e:
            return {"status": "failed", "error_message": str(e)}

    def list_punchh_business(self, query=None):
        try:
            if query is None:
                self.cursor.execute('SELECT id, name, platform_punchh_url FROM punchh_businesses')
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
            else:
                dbquery="SELECT id, name, platform_punchh_url FROM punchh_businesses WHERE name like ?"
                query_parameter = f"%{query}%"
                self.cursor.execute(dbquery, (query_parameter,))
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
        except Exception as e:
            return {"status": "failed", "error_message": str(e)}


    def read_punchh_business(self, punchh_business_id):
        try:
            self.cursor.execute('SELECT * FROM punchh_businesses WHERE id = ?', (punchh_business_id,))
            result = self.cursor.fetchone()
            if result:
                return {"status": "success", "result": result}
            else:
                return {"status": "failed", "error_message": "punchh_business not found"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def update_punchh_business(self, punchh_business_id, name=None, platform_punchh_url=None):
        try:
            if name:
                self.cursor.execute('UPDATE punchh_businesses SET name = ? WHERE id = ?', (name, punchh_business_id))
            if platform_punchh_url:
                self.cursor.execute('UPDATE punchh_businesses SET platform_punchh_url = ? WHERE id = ?', (platform_punchh_url, punchh_business_id))
            self.conn.commit()
            return {"status": "success", "result": "punchh_business updated successfully"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def delete_punchh_business(self, punchh_business_id):
        try:
            self.cursor.execute('DELETE FROM punchh_businesses WHERE id = ?', (punchh_business_id,))
            self.conn.commit()
            return {"status": "success", "result": "punchh_business deleted successfully"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def close(self):
        self.conn.close()
