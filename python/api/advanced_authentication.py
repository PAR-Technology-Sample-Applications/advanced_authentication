# advanced_authentication.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import json
import requests


def get_email_otp(identity_service_url:str, device_id:str, punchh_oauth_client_id:str, 
                  email:str, code_challenge:str  ) -> requests.models.Response:
    """ Calls the Advanced Authentication API /api2/password_less/token to get an OTP for a user

    Arguments: 
        identity_service_url: str - This is the base URL of the Punchh identity service
        device_id: str - This is the (made up) identifier of the user's device.
        punchh_oauth_client_id: str -  This is the OAuth client ID of the business
        email - email address of the user
        code_challenge:str - This is the code challenge required for the PCKE flow
    Returns: 
        requests.models.Response  - This is the class of the HTTP response returned by a requests call. 
    """      

    get_email_otp_body = {
	                        "client": punchh_oauth_client_id,
                            "validation_method": "otp", 
                            "email": email,
                            "code_challenge": code_challenge,
                            "terms_and_conditions": True,
                            "privacy_policy": True
                          }

    get_email_otp_body_string = json.dumps(get_email_otp_body, indent=4)
    #print(get_email_otp_body_string)

    get_email_otp_url = identity_service_url + "/api2/password_less/token"

    get_email_otp_headers = {}
    get_email_otp_headers["Content-Type"] = "application/json"
    get_email_otp_headers["Accept"] = "*/*" 
    get_email_otp_headers["Accept-Language"] = "en"
    get_email_otp_headers["punchh-app-device-id"] = device_id
    get_email_otp_headers["User-Agent"] = "online_ordering_user_agent"


    get_email_otp_response = requests.request("POST",get_email_otp_url, headers=get_email_otp_headers, data=get_email_otp_body_string)

    #debug_response = get_email_otp_response.content.decode()
    #debug_response_status = get_email_otp_response.status_code

    response_body = json.loads(get_email_otp_response.content.decode())
    response_status = get_email_otp_response.status_code


    return {"http_status": response_status, "response_body": response_body}    


def verify_email_otp(identity_service_url:str, device_id:str, punchh_oauth_client_id:str, 
                  email:str, code_verifier:str, otp_token:str  ) -> requests.models.Response:
    """ Calls the Advanced Authentication API /api2/password_less/verify to verify the OTP

    Arguments: 
        identity_service_url: str - This is the base URL of the Punchh identity service
        device_id: str - This is the (made up) identifier of the user's device.
        punchh_oauth_client_id: str -  This is the OAuth client ID of the business
        email - email address of the user
        code_challenge:str - This is the code challenge required for the PCKE flow
    Returns: 
        requests.models.Response  - This is the class of the HTTP response returned by a requests call. 
    """      

    verify_email_otp_body = {
	                          "client": punchh_oauth_client_id,
                              "email": email,
                              "token": otp_token,
                              "code_verifier": code_verifier,
                              "terms_and_conditions": True,
                              "privacy_policy": True
                            }

    verify_email_otp_body_string = json.dumps(verify_email_otp_body, indent=4)
    #print(verify_email_otp_body_string)

    verify_email_otp_url = identity_service_url + "/api2/password_less/verify"

    verify_email_otp_headers = {}
    verify_email_otp_headers["Content-Type"] = "application/json"
    verify_email_otp_headers["Accept"] = "*/*" 
    verify_email_otp_headers["Accept-Language"] = "en"
    verify_email_otp_headers["punchh-app-device-id"] = device_id
    verify_email_otp_headers["User-Agent"] = "online_ordering_user_agent"
    verify_email_otp_headers["client-type"] = "internal_mobile_app"


    verify_email_otp_response = requests.request("POST",verify_email_otp_url, headers=verify_email_otp_headers, data=verify_email_otp_body_string)

    response_body = json.loads(verify_email_otp_response.content.decode())
    response_status = verify_email_otp_response.status_code


    return {"http_status": response_status, "response_body": response_body}    




def get_phone_otp(identity_service_url:str, device_id:str, punchh_oauth_client_id:str, 
                  phone_ext:str, phone:str, code_challenge:str  ) -> requests.models.Response:
    """ Calls the Advanced Authentication API /api2/password_less/token to get an OTP for a user

    Arguments: 
        identity_service_url: str - This is the base URL of the Punchh identity service
        device_id: str - This is the (made up) identifier of the user's device.
        punchh_oauth_client_id: str -  This is the OAuth client ID of the business
        phone_ext - phone extension (i.e. country code). e.g. +1 for North America or +91 for India
        phone - phone number of the user
        code_challenge:str - This is the code challenge required for the PCKE flow
    Returns: 
        requests.models.Response  - This is the class of the HTTP response returned by a requests call. 
    """      

    get_phone_otp_body = {
	                        "client": punchh_oauth_client_id,
                            "validation_method": "otp", 
                            "phone_ext": phone_ext,
                            "phone_number": phone,
                            "code_challenge": code_challenge,
                            "terms_and_conditions": True,
                            "privacy_policy": True

                          }

    get_phone_otp_body_string = json.dumps(get_phone_otp_body, indent=4)

    get_phone_otp_url = identity_service_url + "/api2/password_less/token"

    get_phone_otp_headers = {}
    get_phone_otp_headers["Content-Type"] = "application/json"
    get_phone_otp_headers["Accept"] = "*/*" 
    get_phone_otp_headers["Accept-Language"] = "en"
    get_phone_otp_headers["punchh-app-device-id"] = device_id
    get_phone_otp_headers["User-Agent"] = "online_ordering_user_agent"

    #print(f"get_phone_otp: http body: {get_phone_otp_body_string}")

    get_phone_otp_response = requests.request("POST",get_phone_otp_url, headers=get_phone_otp_headers, data=get_phone_otp_body_string)


    response_body = json.loads(get_phone_otp_response.content.decode())
    response_status = get_phone_otp_response.status_code


    return {"http_status": response_status, "response_body": response_body}    



def verify_phone_otp(identity_service_url:str, device_id:str, punchh_oauth_client_id:str, 
                  phone_ext:str, phone:str, code_verifier:str, otp_token:str  ) -> requests.models.Response:
    """ Calls the Advanced Authentication API /api2/password_less/verify to verify the OTP

    Arguments: 
        identity_service_url: str - This is the base URL of the Punchh identity service
        device_id: str - This is the (made up) identifier of the user's device.
        punchh_oauth_client_id: str -  This is the OAuth client ID of the business
        phone_ext: str - The phone extension (i.e. country code)
        phone: str - phone number  of the user
        code_challenge:str - This is the code challenge required for the PCKE flow
    Returns: 
        requests.models.Response  - This is the class of the HTTP response returned by a requests call. 
    """      

    verify_phone_otp_body = {
	                          "client": punchh_oauth_client_id,
                              "phone_ext": phone_ext,
                              "phone_number": phone, 
                              "token": otp_token,
                              "code_verifier": code_verifier,
                              "terms_and_conditions": True,
                              "privacy_policy": True
                            }

    verify_email_otp_body_string = json.dumps(verify_phone_otp_body, indent=4)
    #print(verify_email_otp_body_string)

    verify_email_otp_url = identity_service_url + "/api2/password_less/verify"

    verify_email_otp_headers = {}
    verify_email_otp_headers["Content-Type"] = "application/json"
    verify_email_otp_headers["Accept"] = "*/*" 
    verify_email_otp_headers["Accept-Language"] = "en"
    verify_email_otp_headers["punchh-app-device-id"] = device_id
    verify_email_otp_headers["User-Agent"] = "online_ordering_user_agent"
    verify_email_otp_headers["client-type"] = "internal_mobile_app"


    verify_email_otp_response = requests.request("POST",verify_email_otp_url, headers=verify_email_otp_headers, data=verify_email_otp_body_string)

    response_body = json.loads(verify_email_otp_response.content.decode())
    response_status = verify_email_otp_response.status_code


    return {"http_status": response_status, "response_body": response_body}    


def refresh_token(identity_service_url:str, device_id:str, punchh_oauth_client_id:str, 
                  refresh_token:str) -> requests.models.Response:
    """ Calls the Advanced Authentication API /api2/password_less/verify to verify the OTP

    Arguments: 
        identity_service_url: str - This is the base URL of the Punchh identity service
        device_id: str - This is the (made up) identifier of the user's device.
        punchh_oauth_client_id: str -  This is the OAuth client ID of the business
        refresh_token:str - This is the token required to refresh all tokens (id_token, access_token, refresh_token)
    Returns: 
        requests.models.Response  - This is the class of the HTTP response returned by a requests call. 
    """      

    refresh_token_body = {
	                        "client": punchh_oauth_client_id,
                            "refresh_token": refresh_token
                         }

    refresh_token_body_string = json.dumps(refresh_token_body, indent=4)

    verify_email_otp_url = identity_service_url + "/api2/password_less/refresh_token"

    verify_email_otp_headers = {}
    verify_email_otp_headers["Content-Type"] = "application/json"
    verify_email_otp_headers["Accept"] = "*/*" 
    verify_email_otp_headers["Accept-Language"] = "en"
    verify_email_otp_headers["punchh-app-device-id"] = device_id
    verify_email_otp_headers["User-Agent"] = "online_ordering_user_agent"
    verify_email_otp_headers["client-type"] = "internal_mobile_app"


    verify_email_otp_response = requests.request("POST",verify_email_otp_url, headers=verify_email_otp_headers, data=refresh_token_body_string)

    response_body = json.loads(verify_email_otp_response.content.decode())
    response_status = verify_email_otp_response.status_code


    return {"http_status": response_status, "response_body": response_body}    

