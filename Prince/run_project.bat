@echo off
echo =====================================================================
echo  CINEMA INTELLIGENCE: Movie Ratings and Box-Office Analysis Platform
echo  Developer: Prince | ABES Engineering College | B.Tech CSE
echo =====================================================================
echo.
echo [1/3] Verifying Python Environment...
python --version
if errorlevel 1 (
    echo Python is not installed or not in PATH!
    pause
    exit /b 1
)

echo.
echo [2/3] Checking Project Data and Database...
python -c "import sqlite3; conn = sqlite3.connect('database/sqlite/movie_analytics.db'); print('SQLite Database verified successfully!')" 2>nul
if errorlevel 1 (
    echo Database not detected. Running data ingestion and pipeline...
    python src/main.py
)

echo.
echo [3/3] Launching Streamlit CINEMA INTELLIGENCE Dashboard...
echo Streamlit will open in your default browser at http://localhost:8501
streamlit run app.py
pause
