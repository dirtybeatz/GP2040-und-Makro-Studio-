@echo off
setlocal
set "SCRIPT=%~dpn0.py"
if not exist "%SCRIPT%" (
    echo [FEHLER] "%SCRIPT%" nicht gefunden.
    pause
    exit /b 1
)
py -3 --version >nul 2>&1
if %errorlevel%==0 (
    py -3 "%SCRIPT%" %*
) else (
    python --version >nul 2>&1
    if %errorlevel%==0 (
        python "%SCRIPT%" %*
    ) else (
        echo [FEHLER] Python 3 nicht gefunden.
        pause
        exit /b 1
    )
)
set "RC=%errorlevel%"
if not "%RC%"=="0" (
    echo.
    echo [HINWEIS] Beendet mit Fehlercode %RC%.
)
pause
exit /b %RC%
