# AlcuraHealthAI

A comprehensive healthcare monitoring platform that leverages artificial intelligence to analyze patient data in real-time. The system automatically processes lab results and X-ray images from connected folders, using machine learning algorithms to identify high-risk patients based on glucose levels and radiological findings.

## Features

- 🔬 **Lab Results Analysis** - Automatic processing of JSON/CSV lab data
- 🩻 **X-Ray Image Analysis** - AI-powered radiological assessment
- 📊 **Real-time Dashboard** - Interactive charts and patient statistics
- ⚠️ **Risk Assessment** - Instant alerts for high-risk patients
- 📁 **Folder Monitoring** - Automatic file detection and processing
- 👤 **Patient Management** - Detailed patient profiles and history

## Tech Stack

- **Frontend**: Vue.js 3, Tailwind CSS, Chart.js
- **Backend**: Node.js, Express.js
- **AI Service**: Python, Flask, OpenCV, PIL
- **Database**: JSON file storage
- **Real-time**: WebSocket connections

## Project Structure

```
AlcuraHealthAI/
├── frontend/          # Vue.js application
├── backend/           # Node.js API server
├── ai_service/        # Python AI analysis service
├── electron/          # Desktop app wrapper
└── TestData/          # Sample test files
```

## Quick Start

### Prerequisites
- Node.js (v16+)
- Python (v3.8+)
- npm or yarn

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/AlcuraHealthAI.git
cd AlcuraHealthAI
```

2. **Install Frontend Dependencies**
```bash
cd frontend
npm install
```

3. **Install Backend Dependencies**
```bash
cd ../backend
npm install
```

4. **Install AI Service Dependencies**
```bash
cd ../ai_service
pip install -r requirements.txt
```

### Running the Application

**Option 1: Use the batch file (Windows)**
```bash
# Double-click start-all.bat or run:
start-all.bat
```

**Option 2: Manual startup**

Open 3 terminals and run:

```bash
# Terminal 1 - AI Service
cd ai_service
python app.py

# Terminal 2 - Backend
cd backend
npm run dev

# Terminal 3 - Frontend
cd frontend
npm run dev
```

### Access the Application
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:3000
- **AI Service**: http://localhost:5000

## Usage

1. **Start all services** using the instructions above
2. **Connect Lab Results Folder** - Select folder containing JSON/CSV lab files
3. **Connect X-Ray Images Folder** - Select folder containing JPG X-ray images
4. **Monitor Dashboard** - View real-time analysis and patient statistics

## Test Data

Sample test data is included:
- `TestLabData/` - 5 lab result files (3 high-risk, 2 normal)
- `TestXRayData/` - 5 X-ray images (2 high-risk, 3 normal)

## Risk Assessment Logic

- **Lab Results**: High risk if glucose > 7.0 mmol/L
- **X-Ray Images**: High risk if average brightness > 120

## API Endpoints

### Backend (Port 3000)
- `GET /api/patients` - Get all patients
- `GET /api/lab-results` - Get lab results
- `GET /api/xray-results` - Get X-ray results
- `POST /api/connect-lab-folder` - Connect lab monitoring
- `POST /api/connect-xray-folder` - Connect X-ray monitoring

### AI Service (Port 5000)
- `POST /analyze-lab` - Analyze lab result file
- `POST /analyze-xray` - Analyze X-ray image

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

Your Name - your.email@example.com
Project Link: https://github.com/yourusername/AlcuraHealthAI