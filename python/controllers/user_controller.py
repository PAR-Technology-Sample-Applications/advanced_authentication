import os
from views  import user_views
from models import user_model


def create_user_handler(params):
    if (isinstance(params, list))   and (len(params) == 2) and (params[0][0]=='name')  and (params[1][0]=='platform_punchh_url'): 
        db = user_model.UserDB('/app/python/db/data/oi_tool.db')
        result = db.create_user(name=params[0][1], platform_punchh_url=params[1][1])

        print(f"DEBUG: just created stack with result: {result}")

        if result['status'] == 'success':
            print(user_views.create_user_view(status="success", 
                                                name=params[0][1], 
                                                platform_punchh_url=params[1][1], 
                                                message=result['message']) 
                )
        else:
            print(user_views.create_user_error_view(error=result['error_message']))
    else:
        print(user_views.create_user_error_view(error="Incorrect CLI parameters"))


def help_create_user_handler():   
    print(user_views.help_create_user_view())

def list_users_handler(params):
    if (isinstance(params, list)) : 
        db_file_name = os.environ['DBFILE']
        db = user_model.UserDB(db_file_name)
        if (len(params) == 1) and (params[0][0] == 'query') :
            result = db.list_users(query=params[0][1])
        else:
            result = db.list_users()


        if result['status'] == 'success':
            print(user_views.list_users_view(status="success", 
                                               result=result['result'], 
                                               message=result['message']) 
                )
        else:
            print(user_views.create_user_error_view(error=result['error_message']))
    else:
        print(user_views.create_user_error_view(error="Incorrect CLI parameters"))

def help_list_users_handler():
    print(user_views.help_list_users_view())