@echo off
echo Setting up AlcuraHealthAI Desktop Application...

echo.
echo Installing main dependencies...
npm install

echo.
echo Installing backend dependencies...
cd backend
npm install
cd ..

echo.
echo Installing frontend dependencies...
cd frontend
npm install
cd ..

echo.
echo Installing AI service dependencies...
cd ai_service
pip install -r requirements.txt
cd ..

echo.
echo Setup complete!
echo.
echo To run in development mode: npm run electron-dev
echo To build for production: npm run dist
echo.
pause