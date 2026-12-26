@echo off
setlocal
call "%~dp0Start-Hub.cmd" --lan %*
exit /b %errorlevel%
