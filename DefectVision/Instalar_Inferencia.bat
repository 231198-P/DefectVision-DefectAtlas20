@echo off
cd /d "%~dp0"
call Iniciar_Windows.bat --inference
exit /b %errorlevel%
