#!/bin/bash
# ==============================================================================
# Start the ServeSync REST API on this computer (macOS / Linux).
#
# Uses a local SQLite database, so no MySQL server and no pip packages are
# needed. The database file is created with demo data the first time this runs.
# Can be run from any directory:
#
#     ./scripts/run_backend.sh
#
# Optional environment variables:
#     PORT          port to listen on               (default 8000)
#     API_HOST      address to listen on            (default 127.0.0.1;
#                   use 0.0.0.0 to reach it from a phone on the same network)
#     PYTHON        Python 3.9+ interpreter to use  (default /usr/bin/python3,
#                   or python3 from PATH if that does not exist)
#     SERVESYNC_DB  SQLite file to use              (default database/servesync_dev.db)
#
# To start again with fresh demo data, delete the database file and rerun.
# ==============================================================================
set -e
cd "$(dirname "$0")/.."

if [ -z "$PYTHON" ]; then
    if [ -x /usr/bin/python3 ]; then PYTHON=/usr/bin/python3; else PYTHON=python3; fi
fi

DB_FILE="${SERVESYNC_DB:-database/servesync_dev.db}"
export PIN_LOOKUP_SECRET="${PIN_LOOKUP_SECRET:-servesync-super-secret-lookup-key-2026-sprint3}"

if [ ! -f "$DB_FILE" ]; then
    echo "Creating the local demo database at $DB_FILE ..."
    "$PYTHON" database/seed_database.py "$DB_FILE"
fi

export DB_NAME="$DB_FILE"
export API_HOST="${API_HOST:-127.0.0.1}"
export PORT="${PORT:-8000}"

echo "ServeSync API starting at http://$API_HOST:$PORT  (press Ctrl+C to stop)"
exec "$PYTHON" -u backend/server.py
