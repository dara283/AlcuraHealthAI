import requests
import json

def check_services():
    print("ALCURA HEALTH DIAGNOSTIC")
    print("=" * 30)
    
    services = {
        "AI Service": "http://localhost:8000",
        "Backend": "http://localhost:5000", 
        "Frontend": "http://localhost:5173"
    }
    
    print("\nChecking Services...")
    for name, url in services.items():
        try:
            response = requests.get(url, timeout=3)
            print(f"OK {name}: RUNNING")
        except:
            print(f"ERROR {name}: NOT RUNNING")
    
    print("\nChecking Database...")
    try:
        response = requests.get("http://localhost:5000/api/dashboard-summary", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"OK Database: CONNECTED")
            print(f"   Labs: {data.get('totalLabs', 0)}")
            print(f"   X-rays: {data.get('totalXrays', 0)}")
        else:
            print(f"ERROR Database: FAILED")
    except:
        print(f"ERROR Database: CONNECTION FAILED")

if __name__ == "__main__":
    check_services()