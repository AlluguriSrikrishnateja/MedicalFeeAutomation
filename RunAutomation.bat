@echo off
title Medical Fee ETL Automation

echo ==================================================
echo        Medical Fee ETL Automation
echo ==================================================
echo.

cd /d "%~dp0"

python src\main.py

echo.
echo ==================================================
echo           Automation Finished
echo ==================================================
pause