import json
from fastapi.testclient import TestClient
from app.main import app

# Initialize the TestClient with the FastAPI app
client = TestClient(app)

def run_demo():
    print("Starting Agentic Fraud Detection Demo...\n")
    
    # Define a sample high-risk transaction
    suspicious_txn = {
        "id": "txn_demo_88",
        "user_id": "usr_alpha",
        "amount": 9500.0,
        "avg_amount": 100.0,
        "location": "London",
        "last_location": "New York",
        "history": ["txn_1", "txn_2", "txn_3", "txn_4"] 
    }
    
    print("Sending Suspicious Transaction:")
    print(json.dumps(suspicious_txn, indent=2))
    
    # Execute the request
    response = client.post("/analyze", json=suspicious_txn)
    
    # Display the result
    print("\nAPI Response (JSON):")
    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
    
    print("\nDemo Complete.")

if __name__ == "__main__":
    run_demo()
