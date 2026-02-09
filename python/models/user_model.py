# user_model.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import sqlite3

class UserDB:
    def __init__(self, db_file_name):
        self.conn = sqlite3.connect(db_file_name)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def create_user(self, name, punchh_business_name, email, phone, phone_ext):
        try:
            self.cursor.execute('''SELECT id FROM punchh_businesses WHERE name=?
                                ''', (punchh_business_name,))
            result = self.cursor.fetchone()
            if result and len(result) ==1:
                punchh_business_id = result[0]
            else:
                return {"status": "failed", "error": f"There is no business named: {punchh_business_name}"}

            self.cursor.execute('''
                INSERT INTO users (name, punchh_business_id, email, phone, phone_ext)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, punchh_business_id, email, phone, phone_ext))
            self.conn.commit()
            self.conn.close()
            return {"status": "success", "message": "user created successfully"}
        except sqlite3.IntegrityError as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}

    def list_users(self, where_name_like=None):
        try:
            if where_name_like is None:
                self.cursor.execute("""SELECT users.id, users.name, pb.name, users.email, users.phone
                                        FROM users 
                                            INNER JOIN punchh_businesses AS pb
                                            ON users.punchh_business_id=pb.id
                                        
                                    """)
                result = self.cursor.fetchall()
                self.conn.close()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
            else:
                dbquery = """SELECT users.id, users.name, pb.name, users.email, users.phone
                                FROM users 
                                    INNER JOIN punchh_businesses AS pb
                                        ON users.punchh_business_id=pb.id
                                WHERE users.name LIKE ? OR users.email LIKE ? OR users.phone LIKE ?
                                    """
                query_parameter = f"%{where_name_like}%"
                self.cursor.execute(dbquery, (query_parameter, query_parameter, query_parameter))
                result = self.cursor.fetchall()
                self.conn.close()
                return {"status": "success", "result": result, "message": f"There are {len(result)} rows"}
        except Exception as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}





    def show_user(self, where_name, where_punchh_business_name):
        try:
            self.cursor.execute("""
                                SELECT users.id, users.name, pb.name, users.device_id, users.email, users.password, users.phone_ext, users.phone, 
                                       users.access_token, users.refresh_token, users.id_token, users.code_challenge, users.code_verifier, 
                                       pb.punchh_oauth_client_id, pb.punchh_oauth_secret, pb.oo_punchh_url, pb.mobile_punchh_url 
                                    FROM users 
                                        INNER JOIN punchh_businesses AS pb ON users.punchh_business_id=pb.id
                                WHERE users.name = ? AND pb.name = ?
                                """, (where_name,where_punchh_business_name,))
            result = self.cursor.fetchone()
            self.conn.close()

            if result:
                return {"status": "success", "result": result}
            else:
                return {"status": "failed", "error": "user not found"}
        except sqlite3.Error as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}


    def update_user(self, where_name=None, where_punchh_business_name=None, email=None, password=None,
                               phone_ext=None, phone=None, access_token=None, refresh_token=None, id_token=None,
                               code_challenge=None, code_verifier=None):
        

        try:
            self.cursor.execute('''SELECT id FROM punchh_businesses WHERE name=?
                                ''', (where_punchh_business_name,))
            result = self.cursor.fetchone()
            if result and len(result) ==1:
                punchh_business_id = result[0]
            else:
                return {"status": "failed", "error": f"There is no business named: {where_punchh_business_name}"}

            if email:
                update_result = self.cursor.execute('UPDATE users SET email = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (email, where_name, punchh_business_id))
            if password:
                update_result = self.cursor.execute('UPDATE users SET password = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (password, where_name, punchh_business_id))
            if phone_ext:
                update_result = self.cursor.execute('UPDATE users SET phone_ext = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (phone_ext, where_name, punchh_business_id))
            if phone:
                update_result = self.cursor.execute('UPDATE users SET phone = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (phone, where_name, punchh_business_id))
            if access_token:
                update_result = self.cursor.execute('UPDATE users SET access_token = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (access_token, where_name, punchh_business_id))
            if refresh_token:
                update_result = self.cursor.execute('UPDATE users SET refresh_token = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (refresh_token, where_name, punchh_business_id))
            if id_token:
                update_result = self.cursor.execute('UPDATE users SET id_token = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (id_token, where_name, punchh_business_id))
            if code_challenge:
                update_result = self.cursor.execute('UPDATE users SET code_challenge = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (code_challenge, where_name, punchh_business_id))
            if code_verifier:
                update_result = self.cursor.execute('UPDATE users SET code_verifier = ? WHERE name = ? AND punchh_business_id = ?', 
                                    (code_verifier, where_name, punchh_business_id))   

            self.conn.commit() # TODO This might not work. Might have to do a conn.commit() after each curosor.execute()
            return {"status": "success", "result": f"User {where_name}, on business: {where_punchh_business_name} updated successfully"}
        except sqlite3.Error as e:
            return {"status": "failed", "error": str(e)}

    def get_advanced_authentication_data(self, where_name=None, where_punchh_business_name=None) :
        try:
            self.cursor.execute("""
                                SELECT users.id, users.device_id, users.email, users.password, users.phone_ext, users.phone, 
                                       users.code_challenge, users.code_verifier, users.refresh_token, users.access_token, users.id_token,
                                       pb.par_identity_service_url, pb.punchh_oauth_client_id
                                    FROM users 
                                        INNER JOIN punchh_businesses AS pb ON users.punchh_business_id=pb.id
                                    WHERE users.name = ? and pb.name = ?
                                """, (where_name, where_punchh_business_name))
            result = self.cursor.fetchone()
            #print(f"get_advanced_authentication_data(): {result.keys()}")

            if result:
                return {"status": "success", "result": result}
            else:
                return {"status": "failed", "error": "user not found"}
        except sqlite3.Error as e:
            return {"status": "failed", "error": str(e)}       






    def delete_user(self, user_id):
        try:
            self.cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            self.conn.commit()
            self.conn.close()
            return {"status": "success", "result": "user deleted successfully"}
        except sqlite3.Error as e:
            self.conn.close()
            return {"status": "failed", "error": str(e)}

    def close(self):
        self.conn.close()
