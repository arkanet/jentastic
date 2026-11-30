@echo off
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "%~dp0serve.py" --lan
    pause
    exit /b
)
where python >nul 2>nul
if %errorlevel%==0 (
    python "%~dp0serve.py" --lan
    pause
    exit /b
)
echo Serve Python 3 per avviare il server.
echo Puoi comunque aprire index.html direttamente nel browser del computer.
pause
