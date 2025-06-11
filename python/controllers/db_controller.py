import sqlite3
from views import db_views
from models import db_model

def save_db_handler(params):
    if (isinstance(params, list)) and (len(params) == 1) and (params[0][0]=='to_seed_file') : 
        db = db_model.DatabaseDB('/app/python/db/data/oi_tool.db')

        result = db.save_db(to_seed_file=params[0][1])

        if 'status' in result and result['status'] == "success":
            print(db_views.initialize_db_view(status="success", 
                                          to_seed_file=params[0][1], 
                                          message=result['message']) 
             )
        else:
            print(db_views.save_db_error_view(error=result['error_message']))
    else:
        print(db_views.save_db_error_view(error="Incorrect CLI parameters"))


def help_save_db_handler():
    print(db_views.help_save_db_view())


def initialize_db_handler(params):
    if (isinstance(params, list)) and (len(params) == 1) and (params[0][0]=='from_seed_file') : 
        db_file_name = os.environ['DBFILE']
        db = db_model.DatabaseDB(db_file_name)

        result = db.initialize_db(from_seed_file=params[0][1])


        print(db_views.initialize_db_view(status="success", 
                                            from_seed_file=params[0][1], 
                                            message=result['message']) 
             )
    else:
        print(db_views.initialize_db_error_view(error="Incorrect CLI parameters"))    


def help_initialize_db_handler():
    print(db_views.help_initialize_db_view())


