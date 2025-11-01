@echo off
echo ========================================
echo Module 2: Define Phase - Batch Renderer
echo ========================================
echo.

cd /d "%~dp0"

echo Starting rendering process...
echo.

python render_module2.py

echo.
echo ========================================
echo Rendering Complete!
echo ========================================
echo.
echo Output location:
echo %CD%\..\media\videos\module2_define_phase\1080p60\
echo.

pause
