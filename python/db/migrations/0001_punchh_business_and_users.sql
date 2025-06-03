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


CREATE TABLE IF NOT EXISTS stacks (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    name                TEXT    UNIQUE NOT NULL,
    platform_punchh_url TEXT    NOT NULL,
    CHECK (
        platform_punchh_url GLOB 'http://*' OR
        platform_punchh_url GLOB 'https://*'
    )
);

