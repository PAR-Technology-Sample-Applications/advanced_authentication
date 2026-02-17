# cli.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import sys
import shlex
from controllers import punchh_business_controller
from controllers import user_controller
from controllers import db_controller
from views import help_view

# Error Codes
UNCLOSED_QUOTE_ERROR = "UNCLOSED_QUOTE_ERROR"

# Command registry to map command strings to handler functions and help handlers
command_registry = {}

def register_command(command_string, handler_function, help_handler_function=None):
    command_registry[command_string] = {
        'handler': handler_function,
        'help_handler': help_handler_function
    }

def parse_command(command):
    try:
        parts = shlex.split(command)
    except ValueError as e:
        # Handle unclosed quotes error
        if "No closing quotation" in str(e):
            return UNCLOSED_QUOTE_ERROR, [], False
        else:
            # Re-raise other ValueError exceptions
            raise e

    # Check if the command is a help command
    is_help_command = parts[0] == "help"
    if is_help_command:
        parts = parts[1:]

    # Find the longest matching command in the registry
    longest_match = None
    for registered_command in command_registry.keys():
        registered_parts = registered_command.split()
        if parts[:len(registered_parts)] == registered_parts:
            if longest_match is None or len(registered_parts) > len(longest_match.split()):
                longest_match = registered_command

    if longest_match is None:
        return None, [], is_help_command

    # Extract the main command and optional parameters
    main_command = longest_match
    optional_params = parts[len(longest_match.split()):]

    # Parse the optional parameters into (name, value) pairs
    params = []
    #print(f"Optional params:  {optional_params}")
    for param in optional_params:
        split_param = param.split('=')

        if len(split_param)==2:
            name = split_param[0]
            value = split_param[1]
            params.append((name, value))

    return main_command, params, is_help_command

def dispatch_command(command):
    #print(f"dispatch_command({command})")
    main_command, params, is_help_command = parse_command(command)

    # Handle unclosed quote error
    if main_command == UNCLOSED_QUOTE_ERROR :
        print(help_view.unclosed_quote_error_view())
        return
    
    #print(f"dispatch_command: {main_command}, {params}, {is_help_command})")
    if main_command in command_registry:
        if is_help_command:
            help_handler = command_registry[main_command]['help_handler']
            if help_handler:
                help_handler()
            else:
                print(f"No help available for '{main_command}'")
        else:
            #print(f"NOT A HELP COMMAND:  {main_command}")
            command_handler = command_registry[main_command]['handler']
            command_handler(params)
    else:
        print("Unknown command:", command)
        print(help_view.help_view())

# Example command handlers

def help_handler():
    print(help_view.help_view())

# Register commands

register_command("create punchh business", 
                 punchh_business_controller.create_punchh_business_handler, 
                 punchh_business_controller.help_create_punchh_business_handler)
register_command("update punchh business", 
                 punchh_business_controller.update_punchh_business_handler, 
                 punchh_business_controller.help_update_punchh_business_handler)
register_command("list punchh businesses" , punchh_business_controller.list_punchh_businesses_handler, 
                                            punchh_business_controller.help_list_punchh_businesses_handler)   
register_command("show punchh business" , punchh_business_controller.show_punchh_business_handler, 
                                          punchh_business_controller.help_show_punchh_business_handler)
register_command("create user", 
                 user_controller.create_user_handler, 
                 user_controller.help_create_user_handler)
register_command("list users" , user_controller.list_users_handler, 
                                user_controller.help_list_users_handler)     
register_command("show user" , user_controller.show_user_handler, 
                               user_controller.help_show_user_handler)
register_command("update user" , user_controller.update_user_handler, 
                                 user_controller.help_update_user_handler)
register_command("get email otp to login" , user_controller.get_email_otp_to_login_handler, 
                                            user_controller.help_get_email_otp_to_login_handler)
register_command("verify email otp to login" , user_controller.verify_email_otp_to_login_handler, 
                                            user_controller.help_verify_email_otp_to_login_handler) 

register_command("get phone otp to login" , user_controller.get_phone_otp_to_login_handler, 
                                            user_controller.help_get_phone_otp_to_login_handler)
register_command("verify phone otp to login" , user_controller.verify_phone_otp_to_login_handler, 
                                               user_controller.help_verify_phone_otp_to_login_handler) 


register_command("refresh token" , user_controller.refresh_token_handler, 
                                   user_controller.help_refresh_token_handler) 

register_command("fetch oo user balance" , user_controller.fetch_oo_user_balance_handler, 
                                           user_controller.help_fetch_oo_user_balance_handler) 

register_command("fetch mobile user balance" , user_controller.fetch_mobile_user_balance_handler, 
                                               user_controller.help_fetch_mobile_user_balance_handler) 

register_command("save db",       db_controller.save_db_handler, db_controller.help_save_db_handler)
register_command("initialize db", db_controller.initialize_db_handler, db_controller.help_initialize_db_handler)






# Main program loop
if __name__ == "__main__":
    print("Enter a command (or 'exit' to quit):")
    while True:
        try:
            command = input("> ")
            if (len(command.split())==1):
                if command.split()[0].lower() == "exit":
                    break
                    sys.exit(0)
            
                if command.split()[0].lower() == "help":
                    help_handler()
            
            if len(command.split()) > 1 :
                dispatch_command(command)

        except KeyboardInterrupt:
            print("\nExiting.")
            break


