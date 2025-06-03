

def initialize_db_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            initialize db error: {params['error']}

            {help_initialize_db_view()}
        '''
    else:
        return '''
            initialize_db_error() - Must pass an argument like 'error=<some string>'
        '''





def initialize_db_view(**params) -> str:
    if ('status' in params) and ('from_seed_file' in params):
        if params['status'] == "Failed" and params['error_message']:
            return f'''
                initialize db from_seed_file={params['from_seed_file']}  failed.

                Error: 
                {params['error_message']}

            '''
        
        if params['status'] == "Success" and ('message' in params):
            return f'''
                Database successfully initialized with {params['from_seed_file']} as a seed file.

                {params['message']}

            '''            

    else:
        return f'''
            initialize_db_view() - params: {params}
        '''




def help_save_db_view() -> str:
    return '''
        Description: Save the database to a seed file. Under the covers, this command dumps
                     the data in the database to a text file using the sqlite `.dump` command. 
                     This command does not save the schema of the database, but it does save
                     the identifier of the last database migration that was run. 

        Syntax: save db to_seed_file=<seed_file>

        Parameters: 
            MANDATORY
                - to_seed_file - This is the name of the seed file. The file must comprise a set of
                                 SQL statements to upload to a database. If you want this file to be
                                 accessible, it must be written to a directory that is volume-mounted
                                 to the container and is therefore accessible outside the container. 
                
        Output:  TODO
            
    '''   

def save_db_error_view(**params) -> str: 
    if params and ('error' in params):
        return f'''
            save db error: {params['error']}

            {help_save_db_view()}
        '''
    else:
        return '''
            initialize_db_error() - Must pass an argument like 'error=<some string>'
        '''



def help_initialize_db_view() -> str:
    return '''
        Description: Initialize the database from a seed file. Under the covers, this command reads
                     the data from a seed file comprising SQL statements from a '.dump' command.
                     This command checks that the schema of the data is of the correct version,
                     

        Syntax: save db from_seed_file=<seed_file>

        Parameters: 
            MANDATORY
                - from_seed_file - This is the name of the seed file. The file must comprise a set of
                                 SQL statements to load to a database. If you want this file to be
                                 accessible, it must be put to a directory that is volume-mounted
                                 to the container and is therefore accessible outside and inside 
                                 the container. 
                
        Output:  TODO
            
    ''' 