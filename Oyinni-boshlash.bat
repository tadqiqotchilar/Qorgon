@echo off
title Qo'rg'on
cd /d "%~dp0"
where node >nul 2>nul || (echo Node.js topilmadi. https://nodejs.org saytidan o'rnating. & pause & exit /b 1)
if not exist node_modules call npm install
if not exist dist\index.html call npm run build
echo O'yin brauzerda ochiladi. O'ynab bo'lguncha bu oynani yopmang.
call npm run play || start http://localhost:5181
pause
