# user_controller.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import os
import random
from views  import user_views
from models import user_model
from utilities import pkce_utils
from api import advanced_authentication
from api import online_ordering
from api import mobile


def create_user_handler(params):
    try: 
        db_file_name = os.environ['DBFILE']
        user_db = user_model.UserDB(db_file_name)

        if (isinstance(params, list))   and (len(params) >= 2) :
            params_dict = dict(params)
            params_keys = params_dict.keys()

            name                     = params_dict['name'] if "name" in params_dict.keys() else None
            punchh_business_name     = params_dict['punchh_business_name'] if "punchh_business_name" in params_keys else None
            email                    = params_dict['email'] if "email" in params_keys else None
            password                 = params_dict['password'] if "password" in params_keys else None
            phone_ext                = params_dict['phone_ext'] if "phone_ext" in params_keys else None
            phone                    = params_dict['phone'] if "phone" in params_keys else None

            result = user_db.create_user(name=name, punchh_business_name=punchh_business_name, 
                                        email=email, phone_ext=phone_ext, phone=phone)
            
            if result['status'] == 'success':
                print(user_views.create_user_view(result=result, params=params))
            else:
                raise Exception(f"database: {result['error']}")
        else: 
            raise Exception("Incorrect number of CLI parameters")
    except Exception as e:
        print(user_views.create_user_error_view(error=f"{e}"))
# create user name="Morarji Desai" punchh_business_name=GGG1 email=md@gov.in.com phone=6135551236




def help_create_user_handler():   
    print(user_views.help_create_user_view())

def list_users_handler(params):
    if (isinstance(params, list)) : 
        db_file_name = os.environ['DBFILE']
        db = user_model.UserDB(db_file_name)
        if (len(params) == 1) and (params[0][0] == 'query') :
            result = db.list_users(where_name_like=params[0][1])
        else:
            result = db.list_users()


        if result['status'] == 'success':
            print(user_views.list_users_view(status="success", 
                                               result=result['result'], 
                                               message=result['message']) 
                )
        else:
            print(user_views.list_users_error_view(error=result['error']))
    else:
        print(user_views.list_users_error_view(error="Incorrect CLI parameters"))

def help_list_users_handler():
    print(user_views.help_list_users_view())

def show_user_handler(params):
    try:
        db_file_name = os.environ['DBFILE']
        user_db = user_model.UserDB(db_file_name)
        if (isinstance(params, list))   and (len(params) == 2) : 
            if (params[0][0] == 'where_name') and (params[1][0]=='where_punchh_business_name') :
                result = user_db.show_user(where_name=params[0][1], where_punchh_business_name=params[1][1])
            else:
                raise Exception(f"Incorrect CLI parameters: {params}")
            
            if result['status'] == 'success':
                print(user_views.show_user_view(result=result) )
            else:
                raise Exception(f"database: {result['error']}")
        else:
            raise Exception(f"Incorrect number of CLI parameters")
            
    except Exception as e:
            print(user_views.show_user_error_view(error=f"{e}"))


def help_show_user_handler():
    print(user_views.help_show_user_view())


def update_user_handler(params):
    try:
        db_file_name = os.environ['DBFILE']
        user_db = user_model.UserDB(db_file_name)
        if (isinstance(params, list))   and (len(params) >= 2) : 
            params_dict = dict(params)

            where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
            where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None
            email                      = params_dict['email'] if "email" in params_dict.keys() else None
            password                   = params_dict['password'] if "password" in params_dict.keys() else None
            phone_ext                  = params_dict['phone_ext'] if "phone_ext" in params_dict.keys() else None
            phone                      = params_dict['phone'] if "phone" in params_dict.keys() else None

            if ( (where_name is not None) and 
                 (where_punchh_business_name is not None) and 
                 ( (email is not None) or (phone is not None) or (phone_ext is not None) ) ):

                result = user_db.update_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name, 
                                            email=email, password=password, phone_ext=phone_ext, phone=phone)
                
                if result['status'] == 'success':
                    print(user_views.update_user_view(result=result, params=params))
                else:
                    #print(user_views.update_user_error_view(error=result['error']))
                    raise Exception(result['error'])
            
            else:
                raise Exception("update user: Incorrect CLI parameters ")
        else: 
            #print(user_views.update_user_error_view(error="Incorrect CLI parameters"))
            raise Exception("update user: Incorrect number of CLI parameters ")
    except Exception as e:
        print(user_views.update_user_error_view(error=f"{e}"))

def help_update_user_handler():
    print(user_views.help_update_user_view())


def get_email_otp_to_login_handler(params):
    db_file_name = os.environ['DBFILE']
    user_db = user_model.UserDB(db_file_name)
    if (isinstance(params, list))   and (len(params) == 2) : 
        params_dict = dict(params)
        where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
        where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None

        # Generate the code verifier and code challenge for the PKCE flow
        code_verifier = pkce_utils.generate_code_verifier(32)
        code_challenge = pkce_utils.generate_code_challenge(code_verifier)

        result = user_db.update_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name, 
                                     code_challenge=code_challenge, code_verifier=code_verifier)
        if result['status'] == 'success':
            aa_data_result = user_db.get_advanced_authentication_data(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

            #print(f"get_email_otp_to_login_handler(): aa_data_result: {aa_data_result['result']['email']}")
            aa_data = aa_data_result['result']

            api_result = advanced_authentication.get_email_otp(identity_service_url=aa_data['par_identity_service_url'], 
                                                               device_id=aa_data['device_id'], 
                                                               punchh_oauth_client_id=aa_data['punchh_oauth_client_id'],
                                                               email=aa_data['email'],
                                                               code_challenge=code_challenge
                                                               )

            print(user_views.get_email_otp_to_login_view(result=api_result, params=params))

            # get email otp to login handler where_name=Jay where_punchh_business_name=MS1
        else:
            print(user_views.get_email_otp_to_login_error_view(error=result['error']))
    else: 
        print(user_views.get_email_otp_to_login_error_view(error="Incorrect CLI parameters"))

def help_get_email_otp_to_login_handler():
    print(user_views.help_get_email_otp_to_login_view())

def verify_email_otp_to_login_handler(params):
    db_file_name = os.environ['DBFILE']
    user_db = user_model.UserDB(db_file_name)
    if (isinstance(params, list))   and (len(params) == 3) : 
        params_dict = dict(params)
        where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
        where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None
        otp_token                  = params_dict['otp_token']


        aa_data_result = user_db.get_advanced_authentication_data(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

        if aa_data_result['status'] == 'success':
            #print(f"verify_email_otp_to_login_handler(): aa_data_result: {aa_data_result['result']['email']}")
            aa_data = aa_data_result['result']

            api_result = advanced_authentication.verify_email_otp( identity_service_url=aa_data['par_identity_service_url'], 
                                                               device_id=aa_data['device_id'], 
                                                               punchh_oauth_client_id=aa_data['punchh_oauth_client_id'],
                                                               email=aa_data['email'],
                                                               code_verifier=aa_data['code_verifier'], 
                                                               otp_token=otp_token
                                                             )

            if (api_result["http_status"] == 200):
                access_token  = api_result['response_body']['data']['access_token']
                id_token      = api_result['response_body']['data']['id_token']
                refresh_token = api_result['response_body']['data']['refresh_token']

                user_db.update_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name,
                                    access_token=access_token, refresh_token=refresh_token, id_token=id_token
                                   )


                print(user_views.verify_email_otp_to_login_view(result=api_result, params=params))
            else:
                print(user_views.verify_email_otp_to_login_view(result=api_result, params=params))

            # get email otp to login handler where_name=Jay where_punchh_business_name=MS1
        else:
            print(user_views.verify_email_otp_to_login_error_view(error=aa_data_result['error']))
    else: 
        print(user_views.verify_email_otp_to_login_error_view(error="Incorrect CLI parameters"))

def help_verify_email_otp_to_login_handler():
    print(user_views.help_verify_email_otp_to_login_view())


def get_phone_otp_to_login_handler(params):
    try:
        db_file_name = os.environ['DBFILE']
        user_db = user_model.UserDB(db_file_name)
        if (isinstance(params, list))   and (len(params) == 2) : 
            params_dict = dict(params)
            where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
            where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None

            # Generate the code verifier and code challenge for the PKCE flow
            code_verifier = pkce_utils.generate_code_verifier(32)
            code_challenge = pkce_utils.generate_code_challenge(code_verifier)

            result = user_db.update_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name, 
                                        code_challenge=code_challenge, code_verifier=code_verifier)
            if result['status'] == 'success':
                aa_data_result = user_db.get_advanced_authentication_data(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

                if aa_data_result['status'] == 'success': 
                    aa_data = aa_data_result['result']

                    api_result = advanced_authentication.get_phone_otp(identity_service_url=aa_data['par_identity_service_url'], 
                                                                device_id=aa_data['device_id'], 
                                                                punchh_oauth_client_id=aa_data['punchh_oauth_client_id'],
                                                                phone_ext=aa_data['phone_ext'],
                                                                phone=aa_data['phone'],
                                                                code_challenge=code_challenge
                                                                )

                    print(user_views.get_email_otp_to_login_view(result=api_result, params=params))
                else: 
                    raise Exception(f"get phone otp to login - update failed: {aa_data_result['error']}")

                # get email otp to login handler where_name=Jay where_punchh_business_name=MS1
            else:
                raise Exception(f"get phone otp to login - Incorrect number of CLI parameters: {result['error']}")
                #print(user_views.get_phone_otp_to_login_error_view(error=result['error']))
        else: 
            raise Exception(f"get phone otp to login - Incorrect number of CLI parameters: {params}")
            #print(user_views.get_phone_otp_to_login_error_view(error="Incorrect CLI parameters"))
    except Exception as e:
        print(user_views.get_phone_otp_to_login_error_view(error=f"{e}") )

def help_get_phone_otp_to_login_handler():
    print(user_views.help_get_phone_otp_to_login_view())



def verify_phone_otp_to_login_handler(params):
    db_file_name = os.environ['DBFILE']
    user_db = user_model.UserDB(db_file_name)
    if (isinstance(params, list))   and (len(params) == 3) : 
        params_dict = dict(params)
        where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
        where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None
        otp_token                  = params_dict['otp_token']


        aa_data_result = user_db.get_advanced_authentication_data(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

        if aa_data_result['status'] == 'success':
            #print(f"verify_email_otp_to_login_handler(): aa_data_result: {aa_data_result['result']['email']}")
            aa_data = aa_data_result['result']

            api_result = advanced_authentication.verify_phone_otp( identity_service_url=aa_data['par_identity_service_url'], 
                                                               device_id=aa_data['device_id'], 
                                                               punchh_oauth_client_id=aa_data['punchh_oauth_client_id'],
                                                               phone_ext=aa_data['phone_ext'],
                                                               phone=aa_data['phone'],
                                                               code_verifier=aa_data['code_verifier'], 
                                                               otp_token=otp_token
                                                             )

            if (api_result["http_status"] == 200):
                access_token  = api_result['response_body']['data']['access_token']
                id_token      = api_result['response_body']['data']['id_token']
                refresh_token = api_result['response_body']['data']['refresh_token']

                user_db.update_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name,
                                    access_token=access_token, refresh_token=refresh_token, id_token=id_token
                                   )


                print(user_views.verify_email_otp_to_login_view(result=api_result, params=params))
            else:
                print(user_views.verify_email_otp_to_login_view(result=api_result, params=params))

            # get email otp to login handler where_name=Jay where_punchh_business_name=MS1
        else:
            print(user_views.verify_email_otp_to_login_error_view(error=aa_data_result['error']))
    else: 
        print(user_views.verify_email_otp_to_login_error_view(error="Incorrect CLI parameters"))

def help_verify_phone_otp_to_login_handler():
    print(user_views.help_verify_phone_otp_to_login_view())





def refresh_token_handler(params):
    db_file_name = os.environ['DBFILE']
    user_db = user_model.UserDB(db_file_name)
    if (isinstance(params, list))   and (len(params) == 2) : 
        params_dict = dict(params)
        where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
        where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None

        aa_data_result = user_db.get_advanced_authentication_data(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

        if aa_data_result['status'] == 'success':
            aa_data = aa_data_result['result']

            api_result = advanced_authentication.refresh_token(identity_service_url=aa_data['par_identity_service_url'], 
                                                               device_id=aa_data['device_id'], 
                                                               punchh_oauth_client_id=aa_data['punchh_oauth_client_id'],
                                                               refresh_token=aa_data['refresh_token']
                                                               )

            if api_result['http_status'] == 200:
                new_access_token = api_result['response_body']['data']['access_token']
                new_id_token = api_result['response_body']['data']['id_token']
                new_refresh_token = api_result['response_body']['data']['refresh_token']

                result = user_db.update_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name,
                                    access_token=new_access_token, refresh_token=new_refresh_token, id_token=new_id_token )

                """
                update_user(self, where_name=None, where_punchh_business_name=None, email=None, password=None,
                               phone_ext=None, phone=None, access_token=None, refresh_token=None, id_token=None,
                               code_challenge=None, code_verifier=None):
                """   

                print(user_views.refresh_token_view(result=api_result, params=params))
            else:
                print(user_views.refresh_token_view(result=api_result, params=params))

        else:
            print(user_views.get_phone_otp_to_login_error_view(error=aa_data_result['error']))
    else: 
        print(user_views.refresh_token_error_view(error="Incorrect CLI parameters"))



def help_refresh_token_handler():
    print(user_views.help_refresh_token_view())



def fetch_oo_user_balance_handler(params): 
    try:
        db_file_name = os.environ['DBFILE']
        user_db = user_model.UserDB(db_file_name)


        if (isinstance(params, list))   and (len(params) == 2) : 
            params_dict = dict(params)
            where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
            where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None

            if (where_name is not None) and (where_punchh_business_name is not None):
                user_data_result = user_db.show_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

                if user_data_result['status'] == 'success':

                    access_token = user_data_result['result']['access_token']
                    id_token =  user_data_result['result']['id_token']
                    oo_punchh_url =  user_data_result['result']['oo_punchh_url']
                    punchh_oauth_client_id =  user_data_result['result']['punchh_oauth_client_id']
                    punchh_oauth_secret =  user_data_result['result']['punchh_oauth_secret']

                    api_result = online_ordering.fetch_oo_user_balance(base_url=oo_punchh_url, punchh_oauth_client_id=punchh_oauth_client_id,
                                                                    punchh_oauth_secret=punchh_oauth_secret,
                                                                    oo_user_id_token=id_token, oo_user_access_token=access_token)

                    print(user_views.fetch_oo_user_balance_view(result=api_result))
                    return
                else:
                    raise Exception(f"fetch oo user balance - user data for name: {where_name}, where_punchh_business_name: {where_punchh_business_name} doesn't exist")
                    print(f"fetch_oo_user_balance: {user_data_result['status']}")
            else:
                raise Exception(f"fetch oo user balance - where_name and where_punchh_business_name must exist already in the system: {params}")
        else:
            raise Exception(f"fetch oo user balance - Incorrect number of parameters: {params}")
    except Exception as e:
        print(user_views.fetch_oo_user_balance_error_view(error=f"{e}"))


def help_fetch_oo_user_balance_handler(): 
    print(user_views.help_fetch_oo_user_balance_view())





def fetch_mobile_user_balance_handler(params): 

    try: 
        db_file_name = os.environ['DBFILE']
        user_db = user_model.UserDB(db_file_name)

        if (isinstance(params, list))   and (len(params) == 2) : 
            params_dict = dict(params)
            where_name                 = params_dict['where_name'] if "where_name" in params_dict.keys() else None
            where_punchh_business_name = params_dict['where_punchh_business_name'] if "where_punchh_business_name" in params_dict.keys() else None

            user_data_result = user_db.show_user(where_name=where_name, where_punchh_business_name=where_punchh_business_name)

            if user_data_result['status'] == 'success':

                access_token = user_data_result['result']['access_token']
                id_token =  user_data_result['result']['id_token']
                mobile_punchh_url =  user_data_result['result']['mobile_punchh_url']
                punchh_oauth_client_id =  user_data_result['result']['punchh_oauth_client_id']
                punchh_oauth_secret =  user_data_result['result']['punchh_oauth_secret']

                api_result = mobile.fetch_mobile_user_balance(base_url=mobile_punchh_url, punchh_oauth_client_id=punchh_oauth_client_id,
                                                                punchh_oauth_secret=punchh_oauth_secret,
                                                                mobile_user_id_token=id_token, mobile_user_access_token=access_token)

                print(user_views.fetch_mobile_user_balance_view(result=api_result))
                return


            else:
                #print(f"fetch_oo_user_balance: {user_data_result['status']}")
                raise Exception(f"user data access problem: \n{user_data_result}")
        else:
            raise Exception(f"Wrong parameters. params: {params}")

        
    except Exception as ex:
        error = f"{ex}"
        print(user_views.fetch_mobile_user_balance_error_view(error=error) )
        return
        

def help_fetch_mobile_user_balance_handler(): 
    print(user_views.help_fetch_mobile_user_balance_view())



