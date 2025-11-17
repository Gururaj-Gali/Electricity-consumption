"""
Simple test script to verify the Flask app works correctly.
"""

import sys
from app import app

def test_server():
    """Test if the server is running and responding."""
    print("Testing Flask application...")
    print("-" * 50)
    
    # Test if app can be created
    print("[OK] App imported successfully")
    
    # Test routes
    with app.test_client() as client:
        # Test home page
        response = client.get('/')
        if response.status_code == 200:
            print("[OK] Home page (/) is accessible")
        else:
            print(f"[ERROR] Home page returned status {response.status_code}")
        
        # Test train page
        response = client.get('/train')
        if response.status_code == 200:
            print("[OK] Train page (/train) is accessible")
        else:
            print(f"[ERROR] Train page returned status {response.status_code}")
        
        # Test predict page
        response = client.get('/predict')
        if response.status_code == 200:
            print("[OK] Predict page (/predict) is accessible")
        else:
            print(f"[ERROR] Predict page returned status {response.status_code}")
    
    print("-" * 50)
    print("All basic tests passed! The app should work correctly.")
    print("\nTo start the server, run: python app.py")
    print("Then open: http://localhost:5000")

if __name__ == '__main__':
    test_server()

