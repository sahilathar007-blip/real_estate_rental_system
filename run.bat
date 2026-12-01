@echo off
title Propio - Real Estate Management System
echo ====================================================================
echo   PROPIO - REAL ESTATE PROPERTY AND RENTAL MANAGEMENT SYSTEM
echo ====================================================================
echo Checking Python environment...
python -m pip install -r requirements.txt
echo.
echo Starting Flask Web Application on http://127.0.0.1:5000 ...
python app.py
pause
