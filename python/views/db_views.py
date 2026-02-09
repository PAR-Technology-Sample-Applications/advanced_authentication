# db_views.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev


def initialize_db_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''\
    initialize db error: {params['error']}

{help_initialize_db_view()}
    '''
    
    else:
        return '''\
    initialize_db_error() - Must pass an argument like 'error=<some string>'

    '''





def initialize_db_view(**params) -> str:
    if ('status' in params) :
        if params['status'] == "failed" and params['error']:
            return f'''\
    initialize db failed.

    Error: 
    {params['error']}

    '''
        
        if params['status'] == "success" and ('message' in params):
            return f'''\
    initialize db: 

    {params['message']}

    '''

    else:
            return f'''\
    initialize_db_view() - params: {params}

    '''




def help_save_db_view() -> str:
    return '''\
    Description: 
        Save the database to a seed file. Under the covers, this command dumps
        the data in the database to a text file using the sqlite `.dump` command. 
        This command does not save the schema of the database, but it does save
        the identifier of the last database migration that was run. 

    Syntax: 
        save db to_seed_file=<seed_file>

    Parameters: 
        MANDATORY
            - to_seed_file - This is the name of the seed file. The file must comprise a set of
                             SQL statements to upload to a database. If you want this file to be
                             accessible, it must be written to a directory that is volume-mounted
                             to the container and is therefore accessible outside the container. 
            
    Output:  
        Success message if file is written to successfully; otherwise, an error message.

    '''   

def save_db_view(**params) -> str:
    if params and ('status' in params):
        if params['status'] == "success" and ('message' in params):
            return f'''\
    save db: 

    {params['message']}

    '''
        
        else:
            return f'''\
    save_db_view() - params: {params}

    '''


def save_db_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''\
    save db error: {params['error']}

{help_save_db_view()}
    '''
   
    else:
        return '''\
    save_db_error() - Must pass an argument like 'error=<some string>'

    '''



def help_initialize_db_view() -> str:
    return '''\
    Description: 
        Initialize the database schema. Under the covers, it reads the schema migrations 
        from the files in /app/db/migrations and runs them in the SQLite database
                
    Syntax: 
        initialize db

    Parameters: 
        None
            
    Output:  
        Success message if the database schema is initialized successfully; otherwise, an error 
        message.
        
    '''