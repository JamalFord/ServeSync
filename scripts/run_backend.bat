@echo off
REM ============================================================================
REM Start the ServeSync REST API on this computer (Windows).
REM
REM Uses a local SQLite database, so no MySQL server and no pip packages are
REM needed. The database file is created with demo data the first time this
REM runs. Needs Python 3.9 or newer on PATH as "python".
REM
REM     scripts\run_backend.bat
REM
REM Optional environment variables: PORT (default 8000), API_HOST (default
REM 127.0.0.1). To start again with fresh demo data, delete
REM database\servesync_dev.db and rerun.
REM ============================================================================
cd /d "%~dp0.."

if "%PIN_LOOKUP_SECRET%"=="" set PIN_LOOKUP_SECRET=servesync-super-secret-lookup-key-2026-sprint3
if "%API_HOST%"=="" set API_HOST=127.0.0.1
if "%PORT%"=="" set PORT=8000

if not exist database\servesync_dev.db (
    echo Creating the local demo database at database\servesync_dev.db ...
    python database\seed_database.py
)

set DB_NAME=database\servesync_dev.db
echo ServeSync API starting at http://%API_HOST%:%PORT%  (press Ctrl+C to stop)
python -u backend\server.py
