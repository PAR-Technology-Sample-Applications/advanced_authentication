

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
            headers = "     id    name         business       email                phone"
            rows=""
            for row in params['result']:
                rows += f"  {row[0]:>5}    {row[1]:<12.12}  {row[2]:<12.12}  {row[3]:<18.18}  {row[4]:<16.16} \n" 

            return f'''
List users. {params['message']}
{headers}
===========================================================================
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
        Syntax: show punchh business name=<name>

        Parameters: These are the mandatory and optional parameters for creating a user:
            MANDATORY 
                name - The name of the user. 
                
        Output:  TODO 
            
    '''

def show_user_view(**params) -> str:
    result = params['result']

    if result['status'] == 'success':
        result_data = result['result']
        
        return f'''
    User :
        id: {result_data[0]} 
        name: {result_data[1]}
        Punchh business: {result_data[2]}
        device id: {result_data[3]}
        email: {result_data[4]}
        password: {result_data[5]}
        phone: {result_data[6]}
        access token: {result_data[7]}
        refresh token: {result_data[8]}
        id token: {result_data[9]}



'''

    else:
        print(result)


#"""SELECT users.id, users.name, pb.name, users.device_id, users.email, users.password, users.phone, users.access_token, users.refresh_token 
#                                  FROM users INNER JOIN punchh_businesses AS pb ON users.punchh_business_id=pb.id
#                                 WHERE users.name = ? 
#"""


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
    
