import os
from views  import user_views
from models import user_model


def create_user_handler(params):
    db_file_name = os.environ['DBFILE']
    user_db = user_model.UserDB(db_file_name)

    if (isinstance(params, list))   and (len(params) >= 2) :
        params_dict = dict(params)
        params_keys = params_dict.keys()

        name                     = params_dict['name'] if "name" in params_dict.keys() else None
        punchh_business_name     = params_dict['punchh_business_name'] if "punchh_business_name" in params_keys else None
        email                    = params_dict['email'] if "email" in params_keys else None
        phone                    = params_dict['phone'] if "phone" in params_keys else None

        result = user_db.create_user(name=name, punchh_business_name=punchh_business_name, 
                                    email=email, phone=phone)
        
        if result['status'] == 'success':
            print(user_views.create_user_view(result=result, params=params))
        else:
            print(user_views.create_user_error_view(error=result['error_message']))
    else: 
        print(user_views.create_user_error_view(error="Incorrect CLI parameters"))

# create user name="Morarji Desai" punchh_business_name=GGG1 email=md@gov.in.com phone=6135551236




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
            print(user_views.list_users_error_view(error=result['error_message']))
    else:
        print(user_views.list_users_error_view(error="Incorrect CLI parameters"))

def help_list_users_handler():
    print(user_views.help_list_users_view())

def show_user_handler(params):
    db_file_name = os.environ['DBFILE']
    user_db = user_model.UserDB(db_file_name)
    if (isinstance(params, list)) : 
        if (len(params) == 1) and (params[0][0] == 'name') :
            result = user_db.show_user(name=params[0][1])
        else:
            print(user_views.show_user_error_view(error="Incorrect CLI parameters"))
            return
        
        if result['status'] == 'success':
            print(user_views.show_user_view(result=result) )
        else:
            print(user_views.show_user_error_view(error=result['error_message']))
    else:
        print(user_views.show_user_error_view(error="Incorrect CLI parameters"))

def help_show_user_handler():
    print(user_views.help_show_user_view())