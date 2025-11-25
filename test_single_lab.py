import requests

# Test single lab file
data = {
    'patient': 'TEST001',
    'glucose': '8.5',
    'cholesterol': '220',
    'red_blood_cells': '4.2'
}

response = requests.post('http://localhost:5000/api/lab', data=data)
print(f"Status: {response.status_code}")
print(f"Response: {response.text}")