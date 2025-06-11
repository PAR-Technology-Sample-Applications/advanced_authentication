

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
        - name - This is the unique name of the Punchh business. 
        - oo_punchh_url - This is the URL to access Punchh Online Ordering APIs. 
        - mobile_punchh_url - This is the URL to access Punchh Mobile APIs
        - par_identity_service_url - This is the URL for Advanced Authentication
        - dashboard_url - This is the URL for the dashboard of the Punchh business
        - punchh_oauth_client_id - This is the client id of the OAuth application
        - punchh_oauth_secret - This is the secret of the OAuth application

        '''


def create_punchh_business_view(**params) -> str:
    print("create_punchh_business_view()")
    if ('result' in params) :
        if params['result']['status'] == "failed" :
            return f'''
                create punchh business {params} failed.

                Error: 
                {params}

            '''
        
        if params['result']['status'] == "success" :
            return f'''
                New Punchh business successfully created 
                {params}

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
                    with a "update punchh business" command:
            MANDATORY 
                name - This is the name of a Punchh business. e.g. <name> could be "MS2". 
            OPTIONAL
                dashboard_url - This is the URL of the Punchh dashboard
                mobile_punchh_url - This is the URL with which to access Punchh Mobile APIs.
                oo_punchh_url - This is the URL with which to access Punchh Online Ordering APIs. 
                par_identity_service_url - This is the URL for the PAR Identity Service.
                punchh_oauth_client_id - This is the OAuth client ID of the Punchh business. 
                punchh_oauth_secret - This is the OAuth secret of the Punchh business.

                
        Output:  TODO 
            
    '''


def list_punchh_businesses_view(**params) -> str:

    print(f"list_punchh_businesses_view(): {params}")

    if ('status' in params) :
        if params['status'] == "failed" and params['error_message']:
            return f'''
                list punchh businesses failed.

                Error: 
                {params['error_message']}

            '''
        
        if params['status'] == "success" and ('message' in params) and ('result' in params):

            headers = "     id    name              dashboard_url"
            rows=""
            for row in params['result']:
                rows += f"  {row[0]:>5}    {row[1]:<12.12}    {row[2]:<30.30} \n" 

            return f'''
List punchh businesses. {params['message']}
{headers}
==================================================
{rows}

            '''            

    else:
        return f'''
            list_punchh_businesses_view() {params}
        '''



def help_list_punchh_businesses_view(**params) -> str:
    return '''
        Description: List all Punchh businesses, or those with a name like the query. 
        Syntax: list punchh businesses query=<query>

        Parameters: These are the mandatory and optional parameters for creating a Punchh business:
            OPTIONAL 
                query - Results will be filtered for a name like the <query> string. 
                
        Output:  TODO 
            
    '''

def help_show_punchh_business_view(**params) -> str:
    return '''
        Description: Show details of a Punchh businesses with a particular name
        Syntax: show punchh business id=<punchh_business_id>

        Parameters: These are the mandatory and optional parameters for creating a Punchh business:
            MANDATORY 
                punchh_business_id - Results will be filtered for a name like the <punchh_business_name> string. 
                
        Output:  TODO 
            
    '''

def show_punchh_business_view(**params) -> str:
    print(f"show_punchh_business_view(): {params}")
    result = params['result']

    if result['status'] == 'success':
        print(result)
        result_data = result['result']
        
        return f'''
    Punchh Business:
        id: {result_data[0]} 
        name: {result_data[1]}
        dashboard_url: {result_data[2]}
        mobile_punchh_url: {result_data[3]}
        oo_punchh_url:{result_data[4]} 
        par_identity_service_url: {result_data[5]}
        punchh_oauth_client_id: {result_data[6]} 
        punchh_oauth_secret: {result_data[7]}


'''


    else:
        print(result)




def show_punchh_business_error_view(**params) -> str: 

    print(f"show_punchh_business_error_view(): {params}")

    if params and ('error' in params):
        return f'''
            create_punchh_business_error: {params['error']}

            {help_create_punchh_business_view()}
        '''
    else:
        return '''
            show_punchh_business_error_view() - Must pass an argument like 'error=<some string>'
        '''

def help_update_punchh_business_view(**params) -> str:
    return '''
        Description: Update a local reference to a Punchh business. In Punchh, it could be on MS1, MS2, or a
                     dedicated Punchh business or a big customer. This call does not update anything on the Punchh
                     dashboard. 
        Syntax: update punchh business <parameter_name>=<parameter_value> ...
                (many <parameter_name=parameter_value> pairs are possible. They are listed below).

        Parameters: These are the mandatory and optional parameters for a Punchh business, but to create
                    a Punchh business, only the name is mandatory. The rest of the parameters can be configured 
                    with a "update punchh business" command:
            MANDATORY 
                where_name - This is the name of a Punchh business.
            OPTIONAL - At least one of these should be there in the parameter list. 
                dashboard_url - This is the URL of the Punchh dashboard
                mobile_punchh_url - This is the URL with which to access Punchh Mobile APIs.
                oo_punchh_url - This is the URL with which to access Punchh Online Ordering APIs. 
                par_identity_service_url - This is the URL for the PAR Identity Service.
                punchh_oauth_client_id - This is the OAuth client ID of the Punchh business. 
                punchh_oauth_secret - This is the OAuth secret of the Punchh business.

                
        Output:  TODO 
            
    '''

def update_punchh_business_view(**params) -> str:
    print("update_punchh_business_view()")
    if ('result' in params) :
        if params['result']['status'] == "failed" :
            return f'''
                update punchh business {params} failed.

                Error: 
                {params}

            '''
        
        if params['result']['status'] == "success" :
            return f'''
                Punchh business successfully updated 
                {params}

            '''            

    else:
        return f'''
            create_punchh_business_view() - params: {params}
        '''

def update_punchh_business_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            update_punchh_business_error_view() : {params['error']}

            {help_update_punchh_business_view()}
        '''
    else:
        return '''
            update_punchh_business_error() - Must pass an argument like 'error=<some string>'
        '''