from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
from io import BytesIO
from PIL import Image
import uvicorn
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="AlcuraHealthAI Service")

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def calculate_lab_risk(lab_data: dict):
    return "High" if lab_data.get("glucose", 0) > 7 else "Normal"

def predict_diseases(lab_data: dict, risk_level: str):
    predictions = []
    glucose = lab_data.get("glucose", 0)
    cholesterol = lab_data.get("cholesterol", 0)
    rbc = lab_data.get("red_blood_cells", 0)
    
    # Diabetes prediction
    if glucose > 7:
        if glucose > 9:
            predictions.append({"disease": "Type 2 Diabetes", "probability": 85, "severity": "High"})
        else:
            predictions.append({"disease": "Pre-diabetes", "probability": 70, "severity": "Medium"})
    
    # Cardiovascular disease prediction
    if cholesterol > 240:
        predictions.append({"disease": "Cardiovascular Disease", "probability": 75, "severity": "High"})
    elif cholesterol > 200:
        predictions.append({"disease": "Hypercholesterolemia", "probability": 60, "severity": "Medium"})
    
    # Anemia prediction
    if rbc < 4.0:
        predictions.append({"disease": "Anemia", "probability": 65, "severity": "Medium"})
    
    # Metabolic syndrome
    if glucose > 7 and cholesterol > 200:
        predictions.append({"disease": "Metabolic Syndrome", "probability": 80, "severity": "High"})
    
    return predictions if predictions else [{"disease": "No significant risk detected", "probability": 95, "severity": "Low"}]

def analyze_xray_image(file_bytes):
    try:
        image = np.array(Image.open(BytesIO(file_bytes)).convert("L"))
        return "High" if np.mean(image) > 120 else "Normal"
    except Exception:
        return "Error"

class LabData(BaseModel):
    patient: str
    glucose: float = 0
    cholesterol: float = 0
    red_blood_cells: float = 0

@app.post("/analyze-lab")
async def analyze_lab(lab_data: LabData):
    risk_level = calculate_lab_risk(lab_data.dict())
    disease_predictions = predict_diseases(lab_data.dict(), risk_level)
    return {
        "patient": lab_data.patient, 
        "riskLevel": risk_level,
        "diseasePredictions": disease_predictions
    }

@app.post("/analyze-xray")
async def analyze_xray(file: UploadFile = File(...), patient: str = ""):
    contents = await file.read()
    risk_level = analyze_xray_image(contents)
    return {"filename": file.filename, "patient": patient, "riskLevel": risk_level}

@app.get("/")
async def root():
    return {"message": "AlcuraHealthAI Service is running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

