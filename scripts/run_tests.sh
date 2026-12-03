#!/bin/bash
# ==============================================================================
# Run the ServeSync automated tests (macOS / Linux).
#
#     ./scripts/run_tests.sh           backend tests only (Python, no setup needed)
#     ./scripts/run_tests.sh --all     backend tests, then the Flutter app tests
#
# The backend tests build a temporary SQLite database for every test and delete
# it afterwards; they do not touch the local or the hosted database.
# ==============================================================================
set -e
cd "$(dirname "$0")/.."

if [ -z "$PYTHON" ]; then
    if [ -x /usr/bin/python3 ]; then PYTHON=/usr/bin/python3; else PYTHON=python3; fi
fi

echo "== Backend tests (Python unittest) =="
"$PYTHON" -m unittest discover -s tests -p 'test_*.py'

if [ "$1" = "--all" ]; then
    echo
    echo "== App tests (flutter test) =="
    (cd mobile && flutter test)
fi
