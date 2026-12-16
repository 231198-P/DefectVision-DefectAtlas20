@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "DV_ENV=.venv-dv"
set "DV_CHECK=import sys,platform; assert sys.version_info[:2] in ((3,11),(3,12),(3,13)) and sys.maxsize.bit_length()==63 and platform.machine().upper() in ('AMD64','X86_64')"
if not exist app.py goto wrongfolder
if exist "%DV_ENV%\Scripts\python.exe" goto checkenv
set "DV_PY=py -3.13"
%DV_PY% -c "%DV_CHECK%" >nul 2>&1
if not errorlevel 1 goto create
set "DV_PY=py -3.12"
%DV_PY% -c "%DV_CHECK%" >nul 2>&1
if not errorlevel 1 goto create
set "DV_PY=py -3.11"
%DV_PY% -c "%DV_CHECK%" >nul 2>&1
if not errorlevel 1 goto create
set "DV_PY=python"
%DV_PY% -c "%DV_CHECK%" >nul 2>&1
if not errorlevel 1 goto create
echo Se necesita Python 3.11, 3.12 o 3.13 de 64 bits (x64).
echo Instala Python desde https://www.python.org/downloads/windows/
echo No se ha modificado tu entorno anterior.
goto error
:create
%DV_PY% -m venv "%DV_ENV%"
if errorlevel 1 goto error
"%DV_ENV%\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error
:checkenv
"%DV_ENV%\Scripts\python.exe" -c "%DV_CHECK%"
if errorlevel 1 goto badenv
"%DV_ENV%\Scripts\python.exe" --version
"%DV_ENV%\Scripts\python.exe" -c "import numpy,PIL; assert int(numpy.__version__.split('.')[0])==2 or numpy.__version__.startswith('1.26.'); assert 10 <= int(PIL.__version__.split('.')[0]) < 13" >nul 2>&1
if not errorlevel 1 goto optional
"%DV_ENV%\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error
"%DV_ENV%\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error
:optional
if /i not "%~1"=="--inference" goto launch
"%DV_ENV%\Scripts\python.exe" -m pip install -r requirements-inference.txt
if errorlevel 1 goto error
"%DV_ENV%\Scripts\python.exe" -c "import tensorflow as tf; print('TensorFlow:', tf.__version__)"
if errorlevel 1 goto error
:launch
"%DV_ENV%\Scripts\python.exe" -u app.py
if errorlevel 1 goto error
exit /b 0
:wrongfolder
echo Copia este archivo a la carpeta DefectVision, junto a app.py.
goto error
:badenv
echo El nuevo entorno no es compatible. Renombra solo .venv-dv y vuelve a iniciar.
goto error
:error
echo No se pudo iniciar. Revisa el mensaje anterior.
pause
exit /b 1
