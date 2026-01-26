# pkce_utils.py
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

import random
import string
import hashlib
import base64


def generate_code_verifier(length):
    characters = string.ascii_letters + string.digits
    code_verifier = ''.join(random.choice(characters) for _ in range(length))
    return code_verifier



def generate_code_challenge(code_verifier):
    # SHA-256 hash of the code verifier
    sha256_hash = hashlib.sha256(code_verifier.encode('utf-8')).digest()

    # Base64 URL-safe encoding without padding
    base64_url_hash = base64.urlsafe_b64encode(sha256_hash).rstrip(b'=').decode('utf-8')

    return base64_url_hash
