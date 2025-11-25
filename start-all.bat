@echo off
echo Starting AlcuraHealthAI System...

echo.
echo Starting AI Service (Port 8000)...
start "AI Service" cmd /k "cd ai_service && python app.py"

timeout /t 3

echo.
echo Starting Backend (Port 5000)...
start "Backend" cmd /k "cd backend && npm run dev"

timeout /t 3

echo.
echo Starting Frontend (Port 5173)...
start "Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo All services started!
echo - AI Service: http://localhost:8000
echo - Backend API: http://localhost:5000
echo - Frontend: http://localhost:5173
echo.
pause