@echo off
setlocal
call "%~dp0Start-Hub.cmd" --app %*
exit /b %errorlevel%
