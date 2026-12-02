@echo off
setlocal
where py >nul 2>nul
if errorlevel 1 goto python
py -3 "%~dp0install_brainseed.py" %*
exit /b %errorlevel%
:python
where python >nul 2>nul
if errorlevel 1 goto missing
python "%~dp0install_brainseed.py" %*
exit /b %errorlevel%
:missing
echo Install Python 3.11 or newer with sqlite3 and venv, then retry. 1>&2
exit /b 1
