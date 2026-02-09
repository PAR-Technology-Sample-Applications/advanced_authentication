# punchh_business_controller.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import os
from views  import punchh_business_views
from models import punchh_business_model


def create_punchh_business_handler(params):
    try:
        db_file_name = os.environ['DBFILE']
        punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)

        if (isinstance(params, list))   and (len(params) >= 1) :
            params_dict = dict(params)
            params_keys = params_dict.keys()
                
            name                     = params_dict['name'] if "name" in params_dict.keys() else None
            dashboard_url            = params_dict['dashboard_url'] if "dashboard_url" in params_keys else None
            mobile_punchh_url        = params_dict['mobile_punchh_url'] if "mobile_punchh_url" in params_keys else None
            oo_punchh_url            = params_dict['oo_punchh_url'] if "oo_punchh_url" in params_keys else None
            par_identity_service_url = params_dict['par_identity_service_url'] if "par_identity_service_url" in params_keys else None
            punchh_oauth_client_id   = params_dict['punchh_oauth_client_id'] if "punchh_oauth_client_id" in params_keys else None
            punchh_oauth_secret      = params_dict['punchh_oauth_secret'] if "punchh_oauth_secret" in params_keys else None

            if ( (name==None) or (dashboard_url==None) ):
                raise Exception("create punchh business: name and/or dashboard_url parameters are missing")
            else: 
                result = punchh_business_db.create_punchh_business(name=name, dashboard_url=dashboard_url, 
                                                            mobile_punchh_url=mobile_punchh_url, oo_punchh_url=oo_punchh_url,
                                                            par_identity_service_url=par_identity_service_url, 
                                                            punchh_oauth_client_id=punchh_oauth_client_id, punchh_oauth_secret=punchh_oauth_secret)
            
                if result['status'] == 'success':
                    print(punchh_business_views.create_punchh_business_view(result=result, params=params))
                else:
                    print(punchh_business_views.create_punchh_business_error_view(error=result['error']))
        else: 
            #print(punchh_business_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))
            raise Exception("Incorrect CLI parameters ")
    except Exception as e:
            print(punchh_business_views.create_punchh_business_error_view(error=f"{e}") )

# create punchh business name="GGG1" dashboard_url="https://abc.def.com/GGG1" par_identity_service_url="https://id.punchh.io"







def help_create_punchh_business_handler():
    print(punchh_business_views.help_create_punchh_business_view())

def list_punchh_businesses_handler(params):
    db_file_name = os.environ['DBFILE']
    punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)

    if (isinstance(params, list)) : 
        punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)
        if (len(params) == 1) and (params[0][0] == 'query') :
            result = punchh_business_db.list_punchh_business(where_name_like=params[0][1])
        else:
            result = punchh_business_db.list_punchh_business()


        if result['status'] == 'success':
            print(punchh_business_views.list_punchh_businesses_view(status="success", 
                                               result=result['result'], 
                                               message=result['message']) 
                )
        else:
            print(punchh_business_views.create_punchh_business_error_view(error=result['error']))
    else:
        print(punchh_business_views.create_punchh_business_error_view(error="Incorrect CLI parameters"))

def help_list_punchh_businesses_handler():
    print(punchh_business_views.help_list_punchh_businesses_view())


def show_punchh_business_handler(params):
    try:
        db_file_name = os.environ['DBFILE']
        punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)
        if (isinstance(params, list)) : 
            if (len(params) == 1) and (params[0][0] == 'name') :
                result = punchh_business_db.show_punchh_business(name=params[0][1])
            else:
                raise Exception("Incorrect CLI parameters")
            
            if result['status'] == 'success':
                print(punchh_business_views.show_punchh_business_view(result=result) )
            else:
                raise Exception(f"database access failed: {result['error']}, business name: {params[0][1]}")
        else:
            print(punchh_business_views.show_punchh_business_error_view(error="Incorrect CLI parameters"))
    except Exception as e:
        print(punchh_business_views.show_punchh_business_error_view(error=f" {e}"))



def help_show_punchh_business_handler():
    print(punchh_business_views.help_show_punchh_business_view())


def update_punchh_business_handler(params):
    try:
        db_file_name = os.environ['DBFILE']
        punchh_business_db = punchh_business_model.PunchhBusinessDB(db_file_name)
        if (isinstance(params, list))   and (len(params) >= 2) : 
            params_dict = dict(params)

            where_name               = params_dict['where_name'] if "where_name" in params_dict.keys() else None
            dashboard_url            = params_dict['dashboard_url'] if "dashboard_url" in params_dict.keys() else None
            mobile_punchh_url        = params_dict['mobile_punchh_url'] if "mobile_punchh_url" in params_dict.keys() else None
            oo_punchh_url            = params_dict['oo_punchh_url'] if "oo_punchh_url" in params_dict.keys() else None
            par_identity_service_url = params_dict['par_identity_service_url'] if "par_identity_service_url" in params_dict.keys() else None
            punchh_oauth_client_id   = params_dict['punchh_oauth_client_id'] if "punchh_oauth_client_id" in params_dict.keys() else None
            punchh_oauth_secret      = params_dict['punchh_oauth_secret'] if "punchh_oauth_secret" in params_dict.keys() else None

            if ( (where_name is not None) and
                 ( (dashboard_url is not None) or (mobile_punchh_url is not None) or (oo_punchh_url is not None) or 
                   (par_identity_service_url is not None) or (punchh_oauth_client_id is not None) or 
                   (punchh_oauth_secret is not None) ) ):
                
                #print(f"DEBUG: Before model call: update_punchh_business_handler(): where_name: {where_name}")


                result = punchh_business_db.update_punchh_business(where_name=where_name, dashboard_url=dashboard_url, 
                                                                mobile_punchh_url=mobile_punchh_url, oo_punchh_url=oo_punchh_url,
                                                                par_identity_service_url=par_identity_service_url, 
                                                                punchh_oauth_client_id=punchh_oauth_client_id, punchh_oauth_secret=punchh_oauth_secret)
                
                #print(f"DEBUG: update_punchh_business_handler(): where_name: {where_name}")

                if result['status'] == 'success':
                    print(punchh_business_views.update_punchh_business_view(result=result, params=params))
                else:
                    #print(punchh_business_views.update_punchh_business_error_view(error=result['error']))
                    raise Exception(result['error'])
            else:
                print(f"DEBUG: update_punchh_business_handler(): {result}")
                raise Exception(result['error']) 

        else: 
            #print(punchh_business_views.update_punchh_business_error_view(error="Incorrect CLI parameters"))
            raise Exception(f"Incorrect CLI parameters ")

    except Exception as e:
        print(punchh_business_views.update_punchh_business_error_view(error=f"Incorrect number of CLI parameters: {e}"))

# update punchh business where_name=GGG1 punchh_oauth_client_id=aaYYaaYY punchh_oauth_secret=XXYYXXYYSecret


def help_update_punchh_business_handler():
    print(punchh_business_views.help_update_punchh_business_view())