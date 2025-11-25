import requests
import json

def reset_system():
    print("Resetting AlcuraHealth AI for Presentation...")
    
    # Check if backend is running
    try:
        response = requests.get("http://localhost:5000/api/dashboard-summary", timeout=5)
        data = response.json()
        print("Backend is running")
        print(f"Current Data: {data.get('totalLabs', 0)} Labs, {data.get('totalXrays', 0)} X-rays")
    except:
        print("Backend not running. Please start services first.")
        return
    
    # Clear all database records
    try:
        response = requests.delete("http://localhost:5000/api/reset-all")
        if response.status_code == 200:
            print("Database cleared successfully")
        else:
            print("Failed to clear database")
    except Exception as e:
        print(f"Error clearing database: {e}")
    
    print("\n🎯 System Reset Complete!")
    print("📋 Dashboard will now show:")
    print("   - 0 Lab Results")
    print("   - 0 X-Ray Results") 
    print("   - 0 Patients")
    print("\n🚀 Ready for presentation!")
    print("   - Login: admin / admin123")
    print("   - URL: http://localhost:5173")

if __name__ == "__main__":
    reset_system()