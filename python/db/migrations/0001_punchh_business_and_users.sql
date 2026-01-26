-- 0001_punchh_business_and_users.sql
-- Copyright © 2026, PAR Technology Incorporated
-- This application is distributable under the terms of O'Saasy License.
-- See LICENSE.txt at the top of the repository or the license template at
-- http://www.osaasy.dev
-- THIS IS FOR THE version_data TABLE
--    Step 1: Create the version_data table with one attribute
CREATE TABLE IF NOT EXISTS version_data (
    latest_migration TEXT
);

INSERT INTO version_data (latest_migration) VALUES ('nothing');

--    Step 2: Create a trigger to prevent more than one row
CREATE TRIGGER limit_to_one_row
BEFORE INSERT ON version_data
WHEN (SELECT COUNT(*) FROM version_data) >= 1
BEGIN
    SELECT RAISE(FAIL, 'Only one row is allowed in table version_data');
END;

-- THIS IS FOR THE stack TABLE


CREATE TABLE IF NOT EXISTS punchh_businesses (
    id                          INTEGER PRIMARY KEY AUTOINCREMENT,
    name                        TEXT    UNIQUE NOT NULL,
    dashboard_url               TEXT    UNIQUE, 
    mobile_punchh_url           TEXT, 
    oo_punchh_url               TEXT, 
    par_identity_service_url    TEXT,
    punchh_oauth_client_id      TEXT, 
    punchh_oauth_secret         TEXT,
    CHECK (
        (dashboard_url IS NULL OR dashboard_url GLOB 'https://*')  AND
        (mobile_punchh_url IS NULL OR mobile_punchh_url GLOB 'https://*')  AND
        (oo_punchh_url IS NULL OR oo_punchh_url GLOB 'https://*')  AND
        (par_identity_service_url IS NULL OR par_identity_service_url GLOB 'https://*') 
    )
);


CREATE TABLE IF NOT EXISTS users (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    punchh_business_id INTEGER NOT NULL,
    name            TEXT NOT NULL,
    device_id       TEXT, 
    email           TEXT,
    password        TEXT, 
    phone_ext       TEXT, 
    phone           TEXT, 
    access_token    TEXT, 
    refresh_token   TEXT, 
    id_token        TEXT,
    code_challenge  TEXT, 
    code_verifier   TEXT,
    UNIQUE(name, punchh_business_id),
    UNIQUE(phone, punchh_business_id),
    UNIQUE(email, punchh_business_id),
    UNIQUE(device_id),
    CHECK (phone_ext LIKE '+%'),
    FOREIGN KEY (punchh_business_id) REFERENCES punchh_businesses(id)
);


PRAGMA foreign_keys=ON;