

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
            create_punchh_business_error: {params['error']}

            {help_create_user_view()}
        '''
    else:
        return '''
            create_user_error() - Must pass an argument like 'error=<some string>'
        '''


def help_show_punchh_business_view(**params) -> str:
    return '''
        Description: Show details of a Punchh businesses with a particular name
        Syntax: show punchh business name=<punchh_business_name>

        Parameters: These are the mandatory and optional parameters for creating a user:
            MANDATORY 
                name - Results will be filtered for a name like the <punchh_business_name> string. 
                
        Output:  TODO 
            
    '''

def list_users_view(**params) -> str:
    if ('status' in params) :
        if params['status'] == "failed" and params['error_message']:
            return f'''
                list stacks failed.

                Error: 
                {params['error_message']}

            '''
        
        if params['status'] == "success" and ('message' in params) and ('result' in params):

            headers = "     id    name              platform_punchh_url"
            rows=""
            for row in params['result']:
                rows += f"  {row[0]:>5}    {row[1]:<12.12}    {row[2]:<30.30} \n" 

            return f'''
List stacks. {params['message']}
{headers}
==================================================
{rows}

            '''            

    else:
        return f'''
            list_stacks_view() {params}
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