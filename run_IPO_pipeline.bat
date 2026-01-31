@echo off
echo ============================================
echo   Running IPO Analysis Master Pipeline
echo ============================================

REM Navigate to project folder
cd /d "C:\Users\Admin\Documents\Monitor the upcoming IPOs on U.S. Stock"

echo.
echo ▶️ Starting Python master.py using Python 3.12.4...
echo.

python main.py

echo.
echo ============================================
echo   Pipeline Finished Successfully!
echo   Press any key to close this window.
echo ============================================
pause >nul
