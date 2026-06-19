@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo [1/2] Создание виртуального окружения...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo [2/2] Установка зависимостей...
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

if not exist ".env" (
    echo Создайте файл .env из .env.example и укажите OPENAI_API_KEY при необходимости.
    copy .env.example .env >nul
)

python app.py
pause
