import requests

def test_disease_prediction():
    print("Testing AI Disease Prediction...")
    
    # Test high risk case
    high_risk_data = {
        "patient": "TEST_HIGH_RISK",
        "glucose": 9.5,
        "cholesterol": 250,
        "red_blood_cells": 3.8
    }
    
    response = requests.post('http://localhost:8000/analyze-lab', json=high_risk_data)
    if response.status_code == 200:
        result = response.json()
        print(f"High Risk Patient: {result['patient']}")
        print(f"Risk Level: {result['riskLevel']}")
        print("Disease Predictions:")
        for pred in result.get('diseasePredictions', []):
            print(f"  - {pred['disease']}: {pred['probability']}% ({pred['severity']} severity)")
    
    print("\n" + "="*50 + "\n")
    
    # Test normal case
    normal_data = {
        "patient": "TEST_NORMAL",
        "glucose": 5.5,
        "cholesterol": 180,
        "red_blood_cells": 4.5
    }
    
    response = requests.post('http://localhost:8000/analyze-lab', json=normal_data)
    if response.status_code == 200:
        result = response.json()
        print(f"Normal Patient: {result['patient']}")
        print(f"Risk Level: {result['riskLevel']}")
        print("Disease Predictions:")
        for pred in result.get('diseasePredictions', []):
            print(f"  - {pred['disease']}: {pred['probability']}% ({pred['severity']} severity)")

if __name__ == "__main__":
    test_disease_prediction()