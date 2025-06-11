import os
from views  import punchh_business_views
from models import punchh_business_model




def create_punchh_business_handler(params):
    db_file_name = os.environ['DBFILE']
    punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)

    if (isinstance(params, list))   and (len(params) >= 1) :
        params_dict = dict(params)
        params_keys = params_dict.keys()

        name = params_dict['name'] if "name" in params_dict.keys() else None
        dashboard_url            = params_dict['dashboard_url'] if "dashboard_url" in params_keys else None
        mobile_punchh_url        = params_dict['mobile_punchh_url'] if "mobile_punchh_url" in params_keys else None
        oo_punchh_url            = params_dict['oo_punchh_url'] if "oo_punchh_url" in params_keys else None
        par_identity_service_url = params_dict['par_identity_service_url'] if "par_identity_service_url" in params_keys else None
        punchh_oauth_client_id   = params_dict['punchh_oauth_client_id'] if "punchh_oauth_client_id" in params_keys else None
        punchh_oauth_secret      = params_dict['punchh_oauth_secret'] if "punchh_oauth_secret" in params_keys else None

        result = punchh_business_db.create_punchh_business(name=name, dashboard_url=dashboard_url, 
                                                           mobile_punchh_url=mobile_punchh_url, oo_punchh_url=oo_punchh_url,
                                                           par_identity_service_url=par_identity_service_url, 
                                                           punchh_oauth_client_id=punchh_oauth_client_id, punchh_oauth_secret=punchh_oauth_secret)
        
        if result['status'] == 'success':
            print(punchh_business_views.create_punchh_business_view(result=result, params=params))
        else:
            print(punchh_business_views.create_punchh_business_error_view(error=result['error_message']))
    else: 
        print(punchh_business_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))

# create punchh business name="GGG1" dashboard_url="https://abc.def.com/GGG1" par_identity_service_url="https://id.punchh.io"







def help_create_punchh_business_handler():
    print(punchh_business_views.help_create_punchh_business_view())

def list_punchh_businesses_handler(params):
    db_file_name = os.environ['DBFILE']
    punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)

    if (isinstance(params, list)) : 
        punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)
        if (len(params) == 1) and (params[0][0] == 'query') :
            result = punchh_business_db.list_punchh_business(query=params[0][1])
        else:
            result = punchh_business_db.list_punchh_business()


        if result['status'] == 'success':
            print(punchh_business_views.list_punchh_businesses_view(status="success", 
                                               result=result['result'], 
                                               message=result['message']) 
                )
        else:
            print(punchh_business_views.create_punchh_business_error_view(error=result['error_message']))
    else:
        print(punchh_business_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))

def help_list_punchh_businesses_handler():
    print(punchh_business_views.help_list_punchh_businesses_view())


def show_punchh_business_handler(params):
    db_file_name = os.environ['DBFILE']
    punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)
    if (isinstance(params, list)) : 
        if (len(params) == 1) and (params[0][0] == 'punchh_business_id') :
            result = punchh_business_db.show_punchh_business(punchh_business_id=params[0][1])
        else:
            print(punchh_business_views.show_punchh_business_error_view(error="Incorrect CLI parameters"))
            return
        
        print(f"show_punchh_business_handler(): {result}")

        if result['status'] == 'success':
            print(punchh_business_views.show_punchh_business_view(result=result) )
        else:
            print(punchh_business_views.show_punchh_business_error_view(error=result['error_message']))
    else:
        print(punchh_business_views.show_punchh_business_error_view(error="Incorrect CLI parameters"))




def help_show_punchh_business_handler():
    print(punchh_business_views.help_show_punchh_business_view())


def update_punchh_business_set_handler(params):
    if (isinstance(params, list))   and (len(params) == 2) and (params[0][0]=='name')  and (params[1][0]=='platform_punchh_url'): 
        db = punchh_business_model.StackDB('/app/python/db/data/oi_tool.db')
        result = db.create_stack(name=params[0][1], platform_punchh_url=params[1][1])

        print(f"DEBUG: just created stack with result: {result}")

        if result['status'] == 'success':
            print(punchh_business_views.create_punchh_business_view(status="success", 
                                                name=params[0][1], 
                                                platform_punchh_url=params[1][1], 
                                                message=result['message']) 
                )
        else:
            print(punchh_business_views.create_punchh_business_error_view(error=result['error_message']))
    else:
        print(punchh_business_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))



def help_update_punchh_business_set_handler():
    print(punchh_business_views.help_update_punchh_business_set_view())