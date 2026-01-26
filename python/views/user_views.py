# user_views.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import json

def create_user_view(**params) -> str:
    if ('result' in params) :
        if params['result']['status'] == "failed" :
            return f'''
                create user {params} failed.

                Error: 
                {params}

            '''
        
        if params['result']['status'] == "success" :
            user_data = dict(params['params'])
            return f'''
                New user successfully created 
                 name: {user_data['name']}, business: {user_data['punchh_business_name']} 
                    email: {user_data['email']}, phone: {user_data['phone']}

            '''            

    else:
        return f'''
            create_user_view() - params: {params}
        '''

# create user name="Amol Kulkarni" punchh_business_name="Foo10" email=ak@ak.in phone=15145551245

def help_create_user_view() -> str:
    return  '''
        Description: This command creates a user in a Punchh business. 

        Syntax: create user name=<user_name> <parameter_name>=<parameter_value>
                (There are many parameters to create a user, which are listed below)

        Parameters: These are the mandatory and optional parameters for creating a user:
            MANDATORY 
                name - This is the name of a user. 
                punchh_business_name - This is the name of the Punchh business in which the
                                       user is created. 
                email - This is the working email address of a user, and it must be unique 
                        within a Punchh business. At least one of email or phone are mandatory.   
                phone_ext - This is the phone extension for the user for international dialing. 
                            (It is +1 for North America and +91 for India)
                phone - This is the working phone number of a user. It must be unique within 
                        a Punchh business. At least one of phone or email are mandatory. 
                
        Output:  TODO 
            
    '''  

def create_user_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            create user error: {params['error']}

            {help_create_user_view()}
        '''
    else:
        return '''
            create user error() - Must pass an argument like 'error=<some string>'
        '''




def list_users_view(**params) -> str:
    if ('status' in params) :
        if params['status'] == "failed" and params['error_message']:
            return f'''
                list users failed.

                Error: 
                {params['error_message']}

            '''
        
        if params['status'] == "success" and ('message' in params) and ('result' in params):
#"users.id, users.name, pb.name, users.email, users.phone"
            headers = "    id    name              business              email               phone"
            rows=""
            for row in params['result']:
                rows += f"  {row[0]:>4}    {row[1]:<16.16}  {row[2]:<16.16}  {row[3]:<22.22}  {row[4]:<13.13} \n" 

            return f'''
List users. {params['message']}
{headers}
=====================================================================================
{rows}

            '''            

    else:
        return f'''
            list_users_view() {params}
        '''



def help_list_users_view(**params) -> str:
    return '''
        Description: List all users, or those with a name like the query. 
        Syntax: list users query=<query>

        Parameters: These are the optional parameters for listing users:
            OPTIONAL 
                query - Results will be filtered for a name like the <query> string. 
                
        Output:  TODO 
            
    '''

def list_users_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            list user error: {params['error']}

            {help_list_users_view()}
        '''
    else:
        return '''
            list users error()'
        '''


def help_show_user_view(**params) -> str:
    return '''
        Description: Show details of a Punchh user with a particular name
        Syntax: show user where_name=<name> where_punchh_business_name=<punchh business name>

        Parameters: These are the mandatory and optional parameters for creating a user:
            MANDATORY 
                where_name - The name of the user. 
                where_punchh_business_name - The name of the Punchh business
                
        Output:  TODO 
            
    '''

def show_user_view(**params) -> str:
    result = params['result']

    if result['status'] == 'success':
        result_data = result['result']
        
        return f'''
    User :
        id:              {result_data[0]} 
        name:            {result_data[1]}
        Punchh business: {result_data[2]}
        device id:       {result_data[3]}
        email:           {result_data[4]}
        password:        {result_data[5]}
        phone_ext:       {result_data[6]}
        phone:           {result_data[7]}
        access token:    {result_data[8]}
        refresh token:   {result_data[9]}
        id token:        {result_data[10]}
        code challenge:  {result_data[11]}
        code verifier:   {result_data[12]}



'''

    else:
        print(result)




def show_user_error_view(**params) -> str: 

    if params and ('error' in params):
        return f'''
            show user - error: {params['error']}

            {help_show_user_view()}
        '''
    else:
        return '''
            show_user_error_view() '
        '''


def update_user_view(**params) -> str:
    result = params['result']
    #print(f"1. update_user_view: params: {params} ")

    if result['status'] == 'success':
        result_data = result['result']
        #print(f"2. update_user_view: result_data: {result_data} ")
        
        return f''' 
        {result_data}


'''

    else:
        print(result)




def update_user_error_view(**params) -> str: 

    if params and ('error' in params):
        return f'''
            show user - error: {params['error']}

            {help_update_user_view()}
        '''
    else:
        return '''
            update_user_error_view() '
        '''
    
def help_update_user_view(**params) -> str:
    return '''
        Description: Update details of a Punchh user with a particular name
        Syntax: update user where_name=<name> <optional_parameter_name>=<optional_parameter_value>

        Parameters: These are the mandatory and optional parameters for updating a user:
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 

            OPTIONAL
                email - This is the email of the user
                phone_ext - This is the phone extension for the user for international dialing. 
                            (It is +1 for North America and +91 for India)
                phone = This is the phone number of the user

                
        Output:  TODO 
            
    '''


def get_email_otp_to_login_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            get email otp to login - error: {params['error']}

            {help_get_email_otp_to_login_view()}
        '''
    else:
        return '''
            get_email_otp_to_login_error_view() '
        '''

def get_email_otp_to_login_view(**params) -> str:
    if params['result']['http_status'] == 200:

        return f"""
    Get Email OTP to Login:
        HTTP Status: {params['result']['http_status']}
        message: {params['result']['response_body']['data']}

"""
    else:
        return f"""
    Get Email OTP to Login
        HTTP Status: {params['result']['http_status']}
        message: {params['result']}
        """

def help_get_email_otp_to_login_view() -> str :
    return '''
        Description: Start login process for a user by sending a one time password (OTP)
                     to their email address. 
        Syntax: get email otp to login where_name=<name> where_punchh_business_name=<business_name>

        Parameters: These are the mandatory and optional parameters for updating a user:
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 


                
        Output:  None. Go check the email for this user, and a message with the OTP should appear soon. 
            



    '''

def help_verify_email_otp_to_login_view() -> str :
    return '''
        Description: Complete the login process for a user by verifying the one time password (OTP)
                     that was sent to their email address. 
        Syntax: verify email otp to login where_name=<name> where_punchh_business_name=<business_name> otp_token=<otp from email>

        Parameters: These are the mandatory parameters for verifying the OTP a user:
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 
                otp_token - This is the one-time-token sent to the email address of this user


                
        Output:  TBD 
            

    '''

def verify_email_otp_to_login_view(**params) -> str:
    result = params['result']

    if result['http_status'] == 200:
        return f"""
            Verify email OTP result:
                HTTP status: {result['http_status']}
                access token: {result['response_body']['data']['access_token']}

                id token: {result['response_body']['data']['id_token']}

                expires in: {result['response_body']['data']['expires_in']} seconds

                refresh token: {result['response_body']['data']['refresh_token']}

            """
    else:
        return f"""
             Verify email OTP result:
                HTTP status: {result['http_status']}
                result: {result['response_body']['errors']}
        """

def verify_email_otp_to_login_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            verify email otp to login - error: {params['error']}

            {help_verify_email_otp_to_login_view()}
        '''
    else:
        return f'''
            get_email_otp_to_login_error_view(): {params} '
        ''' 
    
def refresh_token_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            refresh token - error: {params['error']}

            {help_refresh_token_view()}
        '''
    else:
        return f'''
            get_email_otp_to_login_error_view(): {params} '
        ''' 
    





def get_phone_otp_to_login_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            get phone otp to login - error: {params['error']}

            {help_get_phone_otp_to_login_view()}
        '''
    else:
        return '''
            get_phone_otp_to_login_error_view() '
        '''


def get_phone_otp_to_login_view(**params) -> str:
    return f"""
    Get Phone OTP to Login:
        HTTP Status: {params['result']['http_status']}
        message: {params['result']['response_body']['data']['message']}

"""


def help_get_phone_otp_to_login_view() -> str :
    return '''
        Description: Start login process for a user by sending a one time password (OTP)
                     to their phone. 
        Syntax: get phone otp to login where_name=<name> where_punchh_business_name=<business_name>

        Parameters: These are the mandatory and optional parameters for updating a user:
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 


                
        Output:  None. Go check the email for this user, and a message with the OTP should appear soon. 
            



    '''


def help_verify_phone_otp_to_login_view() -> str :
    return '''
        Description: Complete the login process for a user by verifying the one time password (OTP)
                     that was sent to their phone. 
        Syntax: verify phone otp to login where_name=<name> where_punchh_business_name=<business_name> otp_token=<otp from email>

        Parameters: These are the mandatory parameters for verifying the OTP a user:
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 
                otp_token - This is the one-time-token sent to the phone  of this user


                
        Output:  TBD 
            

    '''

def verify_phone_otp_to_login_view(**params) -> str:
    result = params['result']

    if result['http_status'] == 200:
        return f"""
            Verify phone OTP result:
                HTTP status: {result['http_status']}
                access token: {result['response_body']['data']['access_token']}

                id token: {result['response_body']['data']['id_token']}

                expires in: {result['response_body']['data']['expires_in']} seconds

                refresh token: {result['response_body']['data']['refresh_token']}

            """
    else:
        return f"""
             Verify email OTP result:
                HTTP status: {result['http_status']}
                result: {result['response_body']['errors']}
        """

def verify_phone_otp_to_login_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            verify phone otp to login - error: {params['error']}

            {help_get_phone_otp_to_login_view()}
        '''
    else:
        return f'''
            verify_phone_otp_to_login_error_view(): {params} '
        ''' 
    



def help_refresh_token_view() -> str :
    return '''
        Description: Refresh all tokens (access_token, id_token, refresh_token). 
        Syntax: refresh token where_name=<name> where_punchh_business_name=<business_name>

        Parameters: These are the mandatory for refreshing a user's tokens:
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 


                
        Output:  None. Go check the email for this user, and a message with the OTP should appear soon. 
            



    '''




def refresh_token_view(**params) -> str:
    return f"""
    Refresh Token:
        HTTP Status: {params['result']['http_status']}
        message: {params}

"""




def fetch_oo_user_balance_view(**params): 
    if params and ('error' in params):
        return f'''
            fetch oo user balance - error: {params['error']}

            {help_fetch_oo_user_balance_view()}
        '''
    else:
        fetched_user_data = params['result']
        fetched_user_data_output = json.dumps(fetched_user_data['response_body'], indent=4)

        return f'''
Online Ordering: Fetch User Balance
{fetched_user_data_output} '
        ''' 
    

def fetch_oo_user_balance_error_view(**params): 
    if params and ('error' in params):
        return f'''
            fetch oo user balance - error: {params['error']}

            {help_fetch_oo_user_balance_view()}
        '''
    else:
         return f'''
            fetch oo user balance - error: params: {params}

            {help_fetch_oo_user_balance_view()}
        '''



def help_fetch_oo_user_balance_view(): 
    return '''
        Description: Fetch the user balance using the Online Ordering APIs
        . 
        Syntax: fetch oo user balance where_name=<name> where_punchh_business_name=<business_name>

        Parameters: These are the mandatory parameters for fetching the user balance using the Online Ordering APIs
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 
                
        Output:  TBD 
            

    '''






def fetch_mobile_user_balance_view(**params): 
    if params and ('error' in params):
        return f'''
            fetch mobile user balance - error: {params['error']}

            {help_fetch_mobile_user_balance_view()}
        '''
    else:
        fetched_user_data = params['result']
        fetched_user_data_output = json.dumps(fetched_user_data['response_body'], indent=4)

        return f'''
Mobile: Fetch User Balance
{fetched_user_data_output} '
        ''' 
    
def fetch_mobile_user_balance_error_view(**params): 
    if params and ('error' in params):
        return f'''
            fetch mobile user balance - error: {params['error']}

            {help_fetch_mobile_user_balance_view()}
        '''
    else:
         return f'''
            fetch mobile user balance - error: params: {params}

            {help_fetch_mobile_user_balance_view()}
        '''
    
    
def help_fetch_mobile_user_balance_view(): 
    return '''
        Description: Fetch the user balance using the Mobile APIs
        . 
        Syntax: fetch mobile user balance where_name=<name> where_punchh_business_name=<business_name>

        Parameters: These are the mandatory parameters for fetching the user balance using the Mobile APIs
            MANDATORY 
                where_name - The name of the user. The user must exist in the system.
                where_punchh_business_name - The name of the Punchh business that hosts the user. The 
                                             Punchh business must exist in the system. 
                
        Output:  TBD 
            

    '''

