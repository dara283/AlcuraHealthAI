import requests

# Manual reset by calling MongoDB directly through backend
try:
    # Try different approaches to clear data
    
    # Method 1: Direct reset call
    response = requests.delete("http://localhost:5000/api/reset-all")
    print(f"Reset endpoint: {response.status_code}")
    
    # Method 2: Check if we can access individual endpoints
    lab_response = requests.get("http://localhost:5000/api/lab")
    print(f"Lab endpoint accessible: {lab_response.status_code}")
    
    xray_response = requests.get("http://localhost:5000/api/xray") 
    print(f"X-ray endpoint accessible: {xray_response.status_code}")
    
    # Final check
    summary = requests.get("http://localhost:5000/api/dashboard-summary")
    data = summary.json()
    print(f"Final count: {data.get('totalLabs', 0)} Labs, {data.get('totalXrays', 0)} X-rays")
    
except Exception as e:
    print(f"Error: {e}")