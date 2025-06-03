import os
from views  import punchh_business_views
from models import punchh_business_model




def create_punchh_business_handler(params):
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



def help_create_punchh_business_handler():
    print(punchh_business_views.help_create_punchh_business_view())

def list_punchh_businesses_handler(params):
    if (isinstance(params, list)) : 
        db = punchh_business_model.StackDB('/app/python/db/data/oi_tool.db')
        if (len(params) == 1) and (params[0][0] == 'query') :
            result = db.list_stacks(query=params[0][1])
        else:
            result = db.list_stacks()


        if result['status'] == 'success':
            print(punchh_business_views.list_stacks_view(status="success", 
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
    if (isinstance(params, list)) : 
        db = punchh_business_model.StackDB('/app/python/db/data/oi_tool.db')
        if (len(params) == 1) and (params[0][0] == 'query') :
            result = db.list_stacks(query=params[0][1])
        else:
            result = db.list_stacks()


        if result['status'] == 'success':
            print(punchh_business_views.list_stacks_view(status="success", 
                                               result=result['result'], 
                                               message=result['message']) 
                )
        else:
            print(punchh_business_views.create_punchh_business_error_view(error=result['error_message']))
    else:
        print(punchh_business_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))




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