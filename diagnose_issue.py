#!/usr/bin/env python3
"""
Diagnostic script to identify why results aren't showing
"""
import requests
import json
import os

def check_services():
    print("🔍 ALCURA HEALTH DIAGNOSTIC TOOL")
    print("=" * 50)
    
    services = {
        "AI Service": "http://localhost:8000",
        "Backend API": "http://localhost:5000", 
        "Frontend": "http://localhost:5173"
    }
    
    print("\n📡 Checking Services...")
    for name, url in services.items():
        try:
            response = requests.get(url, timeout=5)
            print(f"✅ {name}: RUNNING ({response.status_code})")
        except requests.exceptions.ConnectionError:
            print(f"❌ {name}: NOT RUNNING")
        except Exception as e:
            print(f"⚠️  {name}: ERROR - {e}")
    
    print("\n🗄️  Checking Database Connection...")
    try:
        response = requests.get("http://localhost:5000/api/dashboard-summary", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Database: CONNECTED")
            print(f"   📊 Total Labs: {data.get('totalLabs', 0)}")
            print(f"   📊 Total X-rays: {data.get('totalXrays', 0)}")
            print(f"   📊 High Risk Labs: {data.get('abnormalLabs', 0)}")
            print(f"   📊 High Risk X-rays: {data.get('abnormalXrays', 0)}")
        else:
            print(f"❌ Database: ERROR ({response.status_code})")
    except Exception as e:
        print(f"❌ Database: CONNECTION FAILED - {e}")
    
    print("\n🧪 Testing AI Analysis...")
    try:
        # Test high risk case
        test_data = {
            "patient": "DIAGNOSTIC_TEST",
            "glucose": 8.5,
            "cholesterol": 200,
            "red_blood_cells": 4.5
        }
        response = requests.post("http://localhost:8000/analyze-lab", json=test_data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ AI Analysis: WORKING")
            print(f"   🎯 Test Result: {result.get('riskLevel')} (Expected: High)")
        else:
            print(f"❌ AI Analysis: ERROR ({response.status_code})")
    except Exception as e:
        print(f"❌ AI Analysis: FAILED - {e}")
    
    print("\n📁 Checking Test Data Files...")
    test_folders = [
        "c:\\Users\\Tolu\\Desktop\\AlcuraHealth\\TestLabData",
        "c:\\Users\\Tolu\\Desktop\\AlcuraHealth\\TestXRayData"
    ]
    
    for folder in test_folders:
        if os.path.exists(folder):
            files = os.listdir(folder)
            print(f"✅ {os.path.basename(folder)}: {len(files)} files")
            for file in files[:3]:  # Show first 3 files
                print(f"   📄 {file}")
        else:
            print(f"❌ {os.path.basename(folder)}: NOT FOUND")
    
    print("\n💡 RECOMMENDATIONS:")
    print("1. Run 'debug_services.bat' to start all services")
    print("2. Check that all services show 'RUNNING' status above")
    print("3. Use the folder monitoring feature in the web interface")
    print("4. Check browser console for any JavaScript errors")
    print("5. Verify MongoDB connection in backend logs")
    
    print("\n🔗 Service URLs:")
    print("   Frontend: http://localhost:5173")
    print("   Backend API: http://localhost:5000/api/dashboard-summary")
    print("   AI Service: http://localhost:8000")

if __name__ == "__main__":
    check_services()