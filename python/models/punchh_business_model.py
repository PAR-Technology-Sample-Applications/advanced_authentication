# punchh_business_model.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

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
            self.conn.close()
            return {"status": "success", "message": "punchh_business created successfully"}
        except sqlite3.IntegrityError as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}


    def list_punchh_business(self, query=None):
        try:
            if query is None:
                self.cursor.execute('SELECT id, name, dashboard_url FROM punchh_businesses')
                result = self.cursor.fetchall()
                self.conn.close()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
            else:
                dbquery="SELECT id, name, dashboard_url FROM punchh_businesses WHERE name like ?"
                query_parameter = f"%{query}%"
                self.cursor.execute(dbquery, (query_parameter,))
                result = self.cursor.fetchall()
                self.conn.close()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
        except Exception as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}


    def show_punchh_business(self, name):
        try:
            self.cursor.execute('SELECT id, name, dashboard_url, mobile_punchh_url, oo_punchh_url, par_identity_service_url, punchh_oauth_client_id, punchh_oauth_secret FROM punchh_businesses WHERE name = ?', 
                        (name,))
            result = self.cursor.fetchone()
            if result:
                self.conn.close()
                return {"status": "success", "result": result}
            else:
                self.conn.close()
                return {"status": "failed", "error": "punchh_business not found"}
        except sqlite3.Error as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}

    def update_punchh_business(self, where_name=None, dashboard_url=None, mobile_punchh_url=None, oo_punchh_url=None,
                               par_identity_service_url=None, punchh_oauth_client_id=None, punchh_oauth_secret=None ):
        
        #print(f"DEBUG: update_punchh_business: upon entry dashboard_url: {dashboard_url}, where_name: {where_name}")

        try:
            if dashboard_url:
                self.cursor.execute('UPDATE punchh_businesses SET dashboard_url = ? WHERE name = ?', 
                                    (dashboard_url, where_name))
                
                update_result = self.cursor.fetchall()
                if len(update_result) == 0:
                    raise Exception(f"database error: no such Punchh business named {where_name}")
                
            if mobile_punchh_url:
                self.cursor.execute('UPDATE punchh_businesses SET mobile_punchh_url = ? WHERE name = ?', 
                                    (mobile_punchh_url, where_name))
                update_result = self.cursor.fetchall()
                if len(update_result) == 0:
                    raise Exception(f"database error: no such Punchh business named {where_name}")
                
            if oo_punchh_url:
                self.cursor.execute('UPDATE punchh_businesses SET oo_punchh_url = ? WHERE name = ?', 
                                    (oo_punchh_url, where_name))
                update_result = self.cursor.fetchall()

                if len(update_result) == 0:
                    raise Exception(f"database error: no such Punchh business named {where_name}")
                
            if par_identity_service_url:
                self.cursor.execute('UPDATE punchh_businesses SET par_identity_service_url = ? WHERE name = ?', 
                                    (par_identity_service_url, where_name))
                update_result = self.cursor.fetchall()

                if len(update_result) == 0:
                    raise Exception(f"database error: no such Punchh business named {where_name}")
                                
            if punchh_oauth_client_id:
                self.cursor.execute('UPDATE punchh_businesses SET punchh_oauth_client_id = ? WHERE name = ?', 
                                    (punchh_oauth_client_id, where_name))
                update_result = self.cursor.fetchall()

                if len(update_result) == 0:
                    raise Exception(f"database error: no such Punchh business named {where_name}")
                
            if punchh_oauth_secret:
                self.cursor.execute('UPDATE punchh_businesses SET punchh_oauth_secret = ? WHERE name = ?', 
                                    (punchh_oauth_secret, where_name))      
                update_result = self.cursor.fetchall()

                if len(update_result) == 0:
                    raise Exception(f"database error: no such Punchh business named {where_name}")          
            
            self.conn.commit() # TODO This might not work. Might have to do a conn.commit() after each curosor.execute()
            self.conn.close()
            return {"status": "success", "result": f"punchh_business {where_name} updated successfully"}
        except Exception as e:     #sqlite3.Error as e:
            #print(f"DEBUG: update_punchh_business: except handler: {e}")
            self.conn.close()
            return {"status": "failed", "error": str(e)}


    def delete_punchh_business(self, punchh_business_id):
        try:
            self.cursor.execute('DELETE FROM punchh_businesses WHERE id = ?', (punchh_business_id,))
            self.conn.commit()
            self.conn.close()
            return {"status": "success", "result": "punchh_business deleted successfully"}
        except sqlite3.Error as e:
            print(f"DEBUG: delete_punchh_business: except handler: {e}")
            self.conn.close()
            return {"status": "failed", "error": str(e)}

    def close(self):
        self.conn.close()
