

def create_punchh_business_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            create_punchh_business_error: {params['error']}

            {help_create_punchh_business_view()}
        '''
    else:
        return '''
            create_punchh_business_error() - Must pass an argument like 'error=<some string>'
        '''


def schema_punchh_business_view(**params) -> str: 
    return f'''
        The 'punchh business' object has the following attributes:
        - id - This is the unique id of the Punchh business in this application. 
        - name - This is the name of the stack. e.g. 'MS2'. This name must be unique in this program. 
        - oo_punchh_url - This is the URL to access Punchh Online Ordering APIs. 
        - mobile_punchh_url - This is the URL to access Punchh Mobile APIs
        - par_identity_service_url - This is the URL for Advanced Authentication
        - dashboard_url - This is the URL for the dashboard of the Punchh business
        - punchh_oauth_client_id - This is the client id of the OAuth application
        - punchh_oauth_secret - This is the secret of the OAuth application

        '''


def create_punchh_business_view(**params) -> str:
    if ('status' in params) and ('name' in params) and ('platform_punchh_url' in params):
        if params['status'] == "Failed" and params['error_message']:
            return f'''
                create stack name={params['name']} platform_punchh_url={params['platform_punchh_url']}  failed.

                Error: 
                {params['error_message']}

            '''
        
        if params['status'] == "Success" and ('message' in params):
            return f'''
                New stack successfully created with
                with name={params['name']} and platform_punchh_url={params['platform_punchh_url']}

                {params['message']}

            '''            

    else:
        return f'''
            create_punchh_business_view() - params: {params}
        '''



def help_create_punchh_business_view(**params) -> str:
    return '''
        Description: Create a reference to a Punchh business. In Punchh, it could be on MS1, MS2, or a
                     dedicated stack or a big customer. In addition to creating a local reference
                     this also creates a Punchh business on the Punchh platform. 
        Syntax: create punchh business name=<name> <parameter_name>=<parameter_value> ...
                (many <parameter_name=parameter_value> pairs are possible. They are listed below).

        Parameters: These are the mandatory  parameters for using a Punchh business, but to create
                    a one only the name is mandatory. The rest of the parameters can be configured 
                    with a "update punchh business set" command:
            MANDATORY 
                name - This is the name of a stack. e.g. <name> could be "MS2". 
                dashboard_url - This is the URL of the Punchh dashboard
                mobile_punchh_url - This is the URL with which to access Punchh Mobile APIs.
                oo_punchh_url - This is the URL with which to access Punchh Online Ordering APIs. 
                par_identity_service_url - This is the URL for the PAR Identity Service.
                punchh_oauth_client_id - This is the OAuth client ID of the Punchh business. 
                punchh_oauth_secret - This is the OAuth secret of the Punchh business.

                
        Output:  TODO 
            
    '''


def list_punchh_businesses_view(**params) -> str:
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



def help_list_punchh_businesses_view(**params) -> str:
    return '''
        Description: List all Punchh businesses, or those with a name like the query. 
        Syntax: list punchh businesses query=<query>

        Parameters: These are the mandatory and optional parameters for creating a stack:
            OPTIONAL 
                query - Results will be filtered for a name like the <query> string. 
                
        Output:  TODO 
            
    '''

def help_show_punchh_business_view(**params) -> str:
    return '''
        Description: Show details of a Punchh businesses with a particular name
        Syntax: show punchh business name=<punchh_business_name>

        Parameters: These are the mandatory and optional parameters for creating a stack:
            MANDATORY 
                name - Results will be filtered for a name like the <punchh_business_name> string. 
                
        Output:  TODO 
            
    '''

def help_update_punchh_business_set_view(**params) -> str:
    return '''
        Description: Update a local reference to a Punchh business. In Punchh, it could be on MS1, MS2, or a
                     dedicated stack or a big customer. This call does not update anything on the Punchh
                     dashboard. 
        Syntax: update punchh business set <parameter_name>=<parameter_value> ...
                (many <parameter_name=parameter_value> pairs are possible. They are listed below).

        Parameters: These are the mandatory and optional parameters for a Punchh business, but to create
                    a stack, only the name is mandatory. The rest of the parameters can be configured 
                    with a "update punchh business set" command:
            MANDATORY 
                name - This is the name of a stack. e.g. <name> could be "MS2". 
                dashboard_url - This is the URL of the Punchh dashboard
                mobile_punchh_url - This is the URL with which to access Punchh Mobile APIs.
                oo_punchh_url - This is the URL with which to access Punchh Online Ordering APIs. 
                par_identity_service_url - This is the URL for the PAR Identity Service.
                punchh_oauth_client_id - This is the OAuth client ID of the Punchh business. 
                punchh_oauth_secret - This is the OAuth secret of the Punchh business.

                
        Output:  TODO 
            
    '''