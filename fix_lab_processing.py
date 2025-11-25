import requests
import json

# Test with proper content-type
data = {
    'patient': 'TEST001',
    'glucose': 8.5,
    'cholesterol': 220,
    'red_blood_cells': 4.2
}

# Try JSON format
response = requests.post('http://localhost:5000/api/lab', 
                        json=data,
                        headers={'Content-Type': 'application/json'})
print(f"JSON Status: {response.status_code}")
print(f"JSON Response: {response.text}")

# Try form data
response2 = requests.post('http://localhost:5000/api/lab', 
                         data=data)
print(f"Form Status: {response2.status_code}")
print(f"Form Response: {response2.text}")