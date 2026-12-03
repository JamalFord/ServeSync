@echo off
REM ============================================================================
REM Run the ServeSync automated tests (Windows).
REM
REM     scripts\run_tests.bat           backend tests only (Python, no setup needed)
REM     scripts\run_tests.bat --all     backend tests, then the Flutter app tests
REM
REM The backend tests build a temporary SQLite database for every test and
REM delete it afterwards; they do not touch the local or the hosted database.
REM ============================================================================
cd /d "%~dp0.."

echo == Backend tests (Python unittest) ==
python -m unittest discover -s tests -p "test_*.py"
if errorlevel 1 exit /b 1

if "%1"=="--all" (
    echo.
    echo == App tests (flutter test) ==
    cd mobile
    flutter test
)
