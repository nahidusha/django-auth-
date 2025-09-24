import requests
import json

# Base URL
BASE_URL = "http://localhost:8000"

# Test credentials
credentials = {
    "username": "nahidusha",
    "password": "nahidusha"
}

def test_jwt_authentication():
    # Step 1: Get JWT tokens
    print("1. Getting JWT tokens...")
    token_response = requests.post(f"{BASE_URL}/api/token/", json=credentials)
    print(f"Status Code: {token_response.status_code}")
    print(f"Response: {token_response.json()}\n")
    
    if token_response.status_code == 200:
        tokens = token_response.json()
        access_token = tokens.get('access')
        refresh_token = tokens.get('refresh')
        
        # Step 2: Access protected endpoint
        print("2. Testing protected endpoint...")
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        protected_response = requests.get(f"{BASE_URL}/api/protected-endpoint/", headers=headers)
        print(f"Status Code: {protected_response.status_code}")
        print(f"Response: {protected_response.text}\n")
        
        # Step 3: Test token refresh
        print("3. Testing token refresh...")
        refresh_data = {"refresh": refresh_token}
        refresh_response = requests.post(f"{BASE_URL}/api/token/refresh/", json=refresh_data)
        print(f"Status Code: {refresh_response.status_code}")
        print(f"Response: {refresh_response.json()}\n")
        
        # Step 4: Verify token (optional)
        print("4. Verifying token...")
        verify_data = {"token": access_token}
        verify_response = requests.post(f"{BASE_URL}/api/token/verify/", json=verify_data)
        print(f"Status Code: {verify_response.status_code}")
        print(f"Response: {verify_response.json()}")
        
    else:
        print("Failed to get tokens")

if __name__ == "__main__":
    test_jwt_authentication()