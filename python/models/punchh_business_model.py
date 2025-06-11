import sqlite3

class PunchhBusinessDB:
    def __init__(self, db_file_name):
        self.conn = sqlite3.connect(db_file_name)
        self.cursor = self.conn.cursor()

    def create_punchh_business(self, name, dashboard_url=None, mobile_punchh_url=None, oo_punchh_url=None,
                               par_identity_service_url=None, punchh_oauth_client_id=None, punchh_oauth_secret=None):

        try:
            self.cursor.execute('''
                INSERT INTO punchh_businesses (name, dashboard_url, mobile_punchh_url, oo_punchh_url, par_identity_service_url, punchh_oauth_client_id, punchh_oauth_secret)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (name, dashboard_url, mobile_punchh_url, oo_punchh_url, par_identity_service_url,punchh_oauth_client_id, punchh_oauth_secret))
            self.conn.commit()
            return {"status": "success", "message": "punchh_business created successfully"}
        except sqlite3.IntegrityError as e:
            return {"status": "failed", "error_message": str(e)}


    def list_punchh_business(self, query=None):
        try:
            if query is None:
                self.cursor.execute('SELECT id, name, dashboard_url FROM punchh_businesses')
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
            else:
                dbquery="SELECT id, name, dashboard_url FROM punchh_businesses WHERE name like ?"
                query_parameter = f"%{query}%"
                self.cursor.execute(dbquery, (query_parameter,))
                result = self.cursor.fetchall()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
        except Exception as e:
            return {"status": "failed", "error_message": str(e)}


    def show_punchh_business(self, punchh_business_id):
        try:
            self.cursor.execute('SELECT id, name, dashboard_url, mobile_punchh_url, oo_punchh_url, par_identity_service_url, punchh_oauth_client_id, punchh_oauth_secret FROM punchh_businesses WHERE id = ?', 
                        (punchh_business_id,))
            result = self.cursor.fetchone()
            if result:
                return {"status": "success", "result": result}
            else:
                return {"status": "failed", "error_message": "punchh_business not found"}
        except sqlite3.Error as e:
            return {"status": "failed", "error_message": str(e)}

    def update_punchh_business(self, punchh_business_id, name=None, dashboard_url=None, mobile_punchh_url=None, oo_punchh_url=None,
                               par_identity_service_url=None, punchh_oauth_client_id=None, punchh_oauth_secret=None ):
        try:
            if name:
                self.cursor.execute('UPDATE punchh_businesses SET name = ? WHERE id = ?', 
                                    (name, punchh_business_id))
            if dashboard_url:
                self.cursor.execute('UPDATE punchh_businesses SET dashboard_url = ? WHERE id = ?', 
                                    (dashboard_url, punchh_business_id))
            if mobile_punchh_url:
                self.cursor.execute('UPDATE punchh_businesses SET mobile_punchh_url = ? WHERE id = ?', 
                                    (mobile_punchh_url, punchh_business_id))
            if oo_punchh_url:
                self.cursor.execute('UPDATE punchh_businesses SET oo_punchh_url = ? WHERE id = ?', 
                                    (oo_punchh_url, punchh_business_id))
            if par_identity_service_url:
                self.cursor.execute('UPDATE punchh_businesses SET par_identity_service_url = ? WHERE id = ?', 
                                    (par_identity_service_url, punchh_business_id))
            if punchh_oauth_client_id:
                self.cursor.execute('UPDATE punchh_businesses SET punchh_oauth_client_id = ? WHERE id = ?', 
                                    (punchh_oauth_client_id, punchh_business_id))
            if punchh_oauth_secret:
                self.cursor.execute('UPDATE punchh_businesses SET punchh_oauth_secret = ? WHERE id = ?', 
                                    (punchh_oauth_secret, punchh_business_id))                
            
            self.conn.commit() # TODO This might not work. Might have to do a conn.commit() after each curosor.execute()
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
