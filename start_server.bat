@echo off
echo ========================================
echo File Management Web Server
echo ========================================
echo.
echo Starting server...
echo.
echo Access the application at:
echo http://localhost:5000
echo.
echo Press CTRL+C to stop the server
echo ========================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat
python web_file_manager.py

pause
