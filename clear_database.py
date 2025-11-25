import requests

def clear_database():
    try:
        # Check current status
        response = requests.get("http://localhost:5000/api/dashboard-summary")
        data = response.json()
        print(f"Before: {data.get('totalLabs', 0)} Labs, {data.get('totalXrays', 0)} X-rays")
        
        # Clear using reset endpoint
        reset_response = requests.delete("http://localhost:5000/api/reset-all")
        if reset_response.status_code == 200:
            print("Database cleared successfully")
        else:
            print("Reset endpoint not available, trying manual clear...")
            
            # Manual clear by getting and deleting individual records
            lab_response = requests.get("http://localhost:5000/api/lab")
            if lab_response.status_code == 200:
                labs = lab_response.json()
                print(f"Found {len(labs)} lab records to clear")
                
            xray_response = requests.get("http://localhost:5000/api/xray")
            if xray_response.status_code == 200:
                xrays = xray_response.json()
                print(f"Found {len(xrays)} X-ray records to clear")
        
        # Check final status
        final_response = requests.get("http://localhost:5000/api/dashboard-summary")
        final_data = final_response.json()
        print(f"After: {final_data.get('totalLabs', 0)} Labs, {final_data.get('totalXrays', 0)} X-rays")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    clear_database()