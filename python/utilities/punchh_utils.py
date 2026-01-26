# punchh_utils.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import hmac
import hashlib

def generate_SHA1_hash(url: str, body: str, punchh_oauth_secret: str) -> str:
    """ Generate a SHA1 hash signature for the x-pch-header

    Arguments: 
        url: str - Full URL of the API endpoint
        body: str - String of the HTTP body
        punchh_oauth_secret: str - The secret of the OAuth application, used to generate the hash

    Returns:
        str - the SHA1 hash of the arguments 
    """

    index = url.find("/api/")
    uri_path = url[index:]
    payload = uri_path + body

    return hmac.new(punchh_oauth_secret.encode(), payload.encode(), hashlib.sha1).hexdigest()



def generate_SHA256_hash(url: str, body: str, punchh_oauth_secret: str) -> str:
    """ Generate a SHA256 hash signature for the x-pch-header

    Arguments: 
        url: str - Full URL of the API endpoint
        body: str - String of the HTTP body
        punchh_oauth_secret: str - The secret of the OAuth application, used to generate the hash

    Returns:
        str - the SHA1 hash of the arguments 
    """    
    
    index = url.find("/api2/")
    uri_path = url[index:]
    payload = uri_path + body
    return hmac.new(punchh_oauth_secret.encode(), payload.encode(), hashlib.sha256).hexdigest()    
