# help_view.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

def help_view() -> str:
    return '''
    Here is a list of commands supported by this tool:
        help
        exit
        create punchh business
        update punchh business 
        list punchh businesses
        show punchh business
        create user
        list users
        show user
        fetch oo user balance
        fetch mobile user balance
        update user 
        get email otp to login
        verify email otp to login
        get phone otp to login
        verify phone otp to login
        refresh  token
        save db
        initialize db

    You can type "help <command>" for more details on a command. e.g. "help create stack"

    '''

def unclosed_quote_error_view() -> str:
    return '''
    ERROR: Unclosed quotation mark detected.
    
    Please ensure all quotation marks (both single ' and double ") are properly closed.
        
    Type 'help' to see all available commands.
    
    '''