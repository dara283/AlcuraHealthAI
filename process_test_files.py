import requests
import json
import os

def process_test_files():
    print("Processing test files...")
    
    # Process lab files
    lab_folder = "c:\\Users\\Tolu\\Desktop\\AlcuraHealth\\TestLabData"
    for filename in os.listdir(lab_folder):
        filepath = os.path.join(lab_folder, filename)
        
        if filename.endswith('.json'):
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            # Send to backend
            lab_data = {
                'patient': data['patient'],
                'glucose': data['glucose'],
                'cholesterol': data['cholesterol'],
                'red_blood_cells': data['red_blood_cells']
            }
            
            response = requests.post('http://localhost:5000/api/lab', json=lab_data)
            print(f"Processed {filename}: {response.status_code}")
            
        elif filename.endswith('.csv'):
            with open(filepath, 'r') as f:
                lines = f.read().strip().split('\n')
                if len(lines) > 1:
                    values = lines[1].split(',')
                    lab_data = {
                        'patient': values[0],
                        'glucose': float(values[1]),
                        'cholesterol': float(values[2]),
                        'red_blood_cells': float(values[3])
                    }
                    
                    response = requests.post('http://localhost:5000/api/lab', json=lab_data)
                    print(f"Processed {filename}: {response.status_code}")
    
    # Process X-ray files
    xray_folder = "c:\\Users\\Tolu\\Desktop\\AlcuraHealth\\TestXRayData"
    for filename in os.listdir(xray_folder):
        if filename.endswith('.jpg'):
            filepath = os.path.join(xray_folder, filename)
            patient_id = filename.split('_')[0]
            
            with open(filepath, 'rb') as f:
                files = {'file': f}
                data = {'patient': patient_id}
                response = requests.post('http://localhost:5000/api/xray', files=files, data=data)
                print(f"Processed {filename}: {response.status_code}")

if __name__ == "__main__":
    process_test_files()