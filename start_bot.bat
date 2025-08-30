@echo off
echo ==========================================
echo    BINANCE FUTURES TRADING BOT
echo         TESTNET VERSION
echo ==========================================
echo.
echo Starting trading bot...
echo.

cd /d "%~dp0"
python cli.py

echo.
echo Trading bot session ended.
pause
