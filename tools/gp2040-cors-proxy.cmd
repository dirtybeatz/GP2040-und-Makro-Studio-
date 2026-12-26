@echo off
setlocal
echo [HINWEIS] Der alte CORS-Proxy (Port 8765) wurde durch gp2040-bridge.py (Port 8787) ersetzt.
echo Starte die einheitliche Hub-Bridge (alle Tools laufen darueber ohne Port-Konflikt)...
echo.
if exist "%~dp0gp2040-bridge.cmd" (
    call "%~dp0gp2040-bridge.cmd" %*
    exit /b %errorlevel%
)
if exist "%~dp0..\gp2040-bridge.cmd" (
    call "%~dp0..\gp2040-bridge.cmd" %*
    exit /b %errorlevel%
)
echo [FEHLER] gp2040-bridge.cmd nicht gefunden.
pause
exit /b 1
