

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path "venv\Scripts\python.exe")) {
    Write-Host "Создание venv и установка зависимостей..."
    python -m venv venv
    & ".\venv\Scripts\pip.exe" install -r requirements.txt
}

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Создан .env из .env.example"
}

# Разрешить входящие подключения (нужны права администратора)
$port = 443
if ($env:FLASK_PORT) { $port = [int]$env:FLASK_PORT }
$ruleName = "PolyStudy Flask $port"
if (-not (Get-NetFirewallRule -DisplayName $ruleName -ErrorAction SilentlyContinue)) {
    try {
        New-NetFirewallRule -DisplayName $ruleName -Direction Inbound -Action Allow -Protocol TCP -LocalPort $port | Out-Null
        Write-Host "Правило брандмауэра добавлено: порт $port"
    } catch {
        Write-Host "Не удалось добавить правило брандмауэра. Запустите PowerShell от администратора или откройте порт $port вручную."
    }
}

& ".\venv\Scripts\python.exe" app.py
