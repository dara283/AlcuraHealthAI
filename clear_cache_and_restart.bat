@echo off
echo Clearing cache and restarting...

echo Stopping processes...
taskkill /f /im electron.exe 2>nul
taskkill /f /im node.exe 2>nul

echo Clearing Electron cache...
rmdir /s /q "%APPDATA%\AlcuraHealthAI" 2>nul
rmdir /s /q "%APPDATA%\Electron" 2>nul

echo Clearing frontend dist...
cd frontend
rmdir /s /q dist 2>nul

echo Starting services...
cd ..\backend
start "Backend" cmd /k "npm run dev"
timeout /t 3

cd ..\frontend  
start "Frontend" cmd /k "npm run dev"
timeout /t 5

cd ..\ai_service
start "AI Service" cmd /k "python app.py"

echo All services restarted with fresh cache!
pause