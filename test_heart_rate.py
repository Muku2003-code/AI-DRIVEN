"""
Quick test script for heart rate detection API
"""
import requests
import base64
import json

# Test the combined emotion + heart rate endpoint
API_URL = "http://localhost:8000/api/heart-rate/combined"

# Create a simple test image (1x1 pixel PNG in base64)
# This is just to test the endpoint structure
test_image_base64 = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

print("Testing Heart Rate Detection API...")
print(f"API URL: {API_URL}")
print()

try:
    # Test the combined endpoint
    response = requests.post(
        API_URL,
        json={"image": test_image_base64},
        timeout=10
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        data = response.json()
        if data.get('success'):
            print("\n✅ API is working!")
            if 'heart_rate' in data:
                print(f"   Heart Rate Service: {data['heart_rate'].get('success', False)}")
            if 'emotion' in data:
                print(f"   Emotion Service: {data['emotion'].get('success', False)}")
        else:
            print("\n⚠️ API responded but detection may have failed")
    else:
        print(f"\n❌ API returned error: {response.status_code}")
        
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend server. Is it running on http://localhost:8000?")
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*50)
print("To test with real images:")
print("1. Open http://localhost:5173/emotion-detection")
print("2. Click 'Start Webcam' or 'Upload & Detect'")
print("3. The system will detect emotions and heart rate")
print("="*50)

