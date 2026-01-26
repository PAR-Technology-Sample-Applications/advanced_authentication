# mobile.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import json
import requests
from utilities import punchh_utils

def fetch_mobile_user_balance(base_url:str , punchh_oauth_client_id: str, punchh_oauth_secret: str, 
                          mobile_user_id_token: str, mobile_user_access_token: str ) -> requests.models.Response:
    """ Calls the Mobile API /api/auth/users/balance to fetch the balance of the new user

    Arguments: 
        base_url: str - This is the base URL of the Punchh environment
        punchh_oauth_client_id: str - This is the OAuth client ID
        punchh_oauth_secret: - This is the OAuth secret
        mobile_user_id_token - This is the id token required to make this API call
        mobile_user_access_token - This is the access token required to make this API call
    Returns: 
        requests.models.Response  - This is the class of the HTTP response returned by a requests call. 
    """      

    fetch_mobile_user_balance_body = {
	                                "client": punchh_oauth_client_id
                                 }

    fetch_mobile_user_balance_body_string = json.dumps(fetch_mobile_user_balance_body, indent=4)
    fetch_mobile_user_balance_url = base_url + "/api2/mobile/users/balance"

    fetch_mobile_user_balance_headers = {}
    fetch_mobile_user_balance_headers["Content-Type"] = "application/json"
    fetch_mobile_user_balance_headers["Accept"] = "application/json" 
    fetch_mobile_user_balance_headers["Accept-Language"] = "en"
    fetch_mobile_user_balance_headers["User-Agent"] = "mobile_user_agent"
    fetch_mobile_user_balance_headers["Authorization"] = f"Bearer {mobile_user_access_token}"
    fetch_mobile_user_balance_headers["id-token"] = f"{mobile_user_id_token}"
    fetch_mobile_user_balance_headers["x-pch-digest"] = punchh_utils.generate_SHA256_hash(fetch_mobile_user_balance_url, fetch_mobile_user_balance_body_string, punchh_oauth_secret )
    fetch_mobile_user_balance_response = requests.request("GET",fetch_mobile_user_balance_url, headers=fetch_mobile_user_balance_headers, data=fetch_mobile_user_balance_body_string)
    
    response_body = json.loads(fetch_mobile_user_balance_response.content.decode())
    response_status = fetch_mobile_user_balance_response.status_code

    return {"http_status": response_status, "response_body": response_body}        
    
