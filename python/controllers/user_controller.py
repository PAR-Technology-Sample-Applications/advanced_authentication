import os
from views  import user_views
from models import user_model

def help_show_punchh_business_handler():
    print(user_views.help_create_user_view())

def create_user_handler(params):
    if (isinstance(params, list))   and (len(params) == 2) and (params[0][0]=='name')  and (params[1][0]=='platform_punchh_url'): 
        db = user_model.StackDB('/app/python/db/data/oi_tool.db')
        result = db.create_stack(name=params[0][1], platform_punchh_url=params[1][1])

        print(f"DEBUG: just created stack with result: {result}")

        if result['status'] == 'success':
            print(user_views.create_punchh_business_view(status="success", 
                                                name=params[0][1], 
                                                platform_punchh_url=params[1][1], 
                                                message=result['message']) 
                )
        else:
            print(user_views.create_punchh_business_error_view(error=result['error_message']))
    else:
        print(user_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))


def help_create_user_handler():   
    print(user_views.help_create_user_view())

