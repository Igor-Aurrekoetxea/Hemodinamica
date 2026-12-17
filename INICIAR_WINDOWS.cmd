@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel% equ 0 (
  py -3 iniciar_windows.py
  goto :eof
)
where python >nul 2>nul
if %errorlevel% equ 0 (
  python iniciar_windows.py
  goto :eof
)
echo Python 3 no se encuentra instalado.
echo Puedes abrir index.html directamente con Edge o Chrome sin instalar la PWA.
pause
