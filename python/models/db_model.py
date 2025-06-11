import sqlite3
import os

class DatabaseDB:
    def __init__(self, db_file_name):
        self.conn = sqlite3.connect(db_file_name)
        self.cursor = self.conn.cursor()

    def initialize_db(self, from_seed_file=None):
        try:
            migrations_dir = '/app/python/db/migrations'
            migration_files = sorted([os.path.join(migrations_dir, f) for f in os.listdir('/app/python/db/migrations')])

            for migration_file_name in migration_files:
                # Read the SQL file
                with open(migration_file_name, 'r') as migration_file:
                    sql_migration_script = migration_file.read()

                # Execute the SQL script
                self.cursor.executescript(sql_migration_script)

                # Commit the changes and close the connection
                self.conn.commit()
            
                # Update the latest_migration of the version_data table.
                self.cursor.execute('UPDATE version_data SET latest_migration = ? ', (migration_file,))
                self.conn.commit()
                print(f"The migration {migration_file} has been imported")

            with open(from_seed_file, 'r') as seed_file:
                sql_script = seed_file.read()

            self.conn.close()
            return {"status": "success", "result": "Stack updated successfully"}
        except Exception as e:
            return {"status": "failed", "error_message": str(e)}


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
