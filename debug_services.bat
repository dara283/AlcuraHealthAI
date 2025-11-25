@echo off
echo 🔧 AlcuraHealth Debug Services
echo ================================

echo.
echo 📋 Checking Python installation...
python --version
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python 3.8+
    pause
    exit /b 1
)

echo.
echo 📋 Checking Node.js installation...
node --version
if %errorlevel% neq 0 (
    echo ❌ Node.js not found! Please install Node.js
    pause
    exit /b 1
)

echo.
echo 📦 Installing AI Service dependencies...
cd ai_service
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install Python dependencies
    pause
    exit /b 1
)

echo.
echo 🚀 Starting AI Service...
start "AI Service" cmd /k "python app.py"
timeout /t 3

echo.
echo 📦 Installing Backend dependencies...
cd ..\backend
npm install
if %errorlevel% neq 0 (
    echo ❌ Failed to install Node.js dependencies
    pause
    exit /b 1
)

echo.
echo 🚀 Starting Backend Service...
start "Backend Service" cmd /k "npm run dev"
timeout /t 3

echo.
echo 📦 Installing Frontend dependencies...
cd ..\frontend
npm install
if %errorlevel% neq 0 (
    echo ❌ Failed to install Frontend dependencies
    pause
    exit /b 1
)

echo.
echo 🚀 Starting Frontend Service...
start "Frontend Service" cmd /k "npm run dev"
timeout /t 5

echo.
echo 🧪 Testing AI Service...
cd ..
python test_ai_service.py

echo.
echo ✅ All services started! Check the opened windows.
echo 📊 Frontend: http://localhost:5173
echo 🔧 Backend: http://localhost:5000
echo 🤖 AI Service: http://localhost:8000
echo.
pause