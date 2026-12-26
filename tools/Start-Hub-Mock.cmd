@echo off
setlocal
call "%~dp0Start-Hub.cmd" --mock %*
exit /b %errorlevel%
