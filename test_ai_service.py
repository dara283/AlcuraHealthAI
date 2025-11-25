#!/usr/bin/env python3
"""
Test script to verify AI service is working correctly
"""
import requests
import json

def test_ai_service():
    base_url = "http://localhost:8000"
    
    print("🧪 Testing AI Service...")
    
    # Test 1: Check if service is running
    try:
        response = requests.get(f"{base_url}/")
        print(f"✅ Service Status: {response.json()}")
    except Exception as e:
        print(f"❌ Service not running: {e}")
        return False
    
    # Test 2: Test lab analysis
    try:
        lab_data = {
            "patient": "TEST001",
            "glucose": 8.5,
            "cholesterol": 200,
            "red_blood_cells": 4.5
        }
        response = requests.post(f"{base_url}/analyze-lab", json=lab_data)
        result = response.json()
        print(f"✅ Lab Analysis: {result}")
        
        # Should be High risk (glucose > 7)
        if result["riskLevel"] == "High":
            print("✅ Lab risk calculation correct")
        else:
            print("❌ Lab risk calculation incorrect")
            
    except Exception as e:
        print(f"❌ Lab analysis failed: {e}")
        return False
    
    # Test 3: Test with normal values
    try:
        lab_data = {
            "patient": "TEST002", 
            "glucose": 5.2,
            "cholesterol": 180,
            "red_blood_cells": 4.2
        }
        response = requests.post(f"{base_url}/analyze-lab", json=lab_data)
        result = response.json()
        print(f"✅ Normal Lab Analysis: {result}")
        
        # Should be Normal risk (glucose <= 7)
        if result["riskLevel"] == "Normal":
            print("✅ Normal lab risk calculation correct")
        else:
            print("❌ Normal lab risk calculation incorrect")
            
    except Exception as e:
        print(f"❌ Normal lab analysis failed: {e}")
        return False
    
    print("🎉 AI Service tests completed successfully!")
    return True

if __name__ == "__main__":
    test_ai_service()