# db_model.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import sqlite3
import os
#from pathlib import Path

class DatabaseDB:
    def __init__(self, db_file_name):
        # create directories for the database file if they do not exist
        db_file_path = db_file_name
        os.makedirs(os.path.dirname(db_file_name), exist_ok=True)

        self.conn = sqlite3.connect(db_file_path)
        self.cursor = self.conn.cursor()

    def initialize_db(self):
        try:
            migrations_dir = '/app/python/db/migrations'
            migration_files = sorted([os.path.join(migrations_dir, f) for f in os.listdir('/app/python/db/migrations')])

            migration_successes = []

            for migration_file_name in migration_files:
                # Read the SQL file
                with open(migration_file_name, 'r') as migration_file:
                    sql_migration_script = migration_file.read()

                # Execute the SQL script
                self.cursor.executescript(sql_migration_script)

                # Commit the changes and close the connection
                self.conn.commit()
            
                # Update the latest_migration of the version_data table.
                self.cursor.execute("UPDATE version_data SET latest_migration = ? ", (migration_file_name,))
                self.conn.commit()
                migration_successes.append(migration_file_name)

            self.conn.close()
            filenames = ",".join(migration_successes)
            return {"status": "success", "message": f"Database updated successfully. The files {filenames} were imported into the database schema."}
        except Exception as e:
            return {"status": "failed", "error": str(e)}


    def save_db(self, to_seed_file):
        try:
            self.cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = self.cursor.fetchall()

            with open(to_seed_file, 'w') as seed_file:
                for table in tables:
                    table_name = table[0]
                    query = f"SELECT * FROM {table_name}"
                    self.cursor.execute(query)
                    #self.cursor.execute("SELECT * FROM stacks")
                    rows = self.cursor.fetchall()
                    for row in rows:
                        seed_file.write(f"INSERT INTO {table_name} VALUES {row};\n")

            return {"status": "success", "message": f"Database saved to {to_seed_file}"}
        except Exception as e:
            return {"status": "failed", "error_message": str(e)}



    def close(self):
        self.conn.close()
