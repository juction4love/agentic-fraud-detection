from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_analyze_flow_allow():
    txn = {
        "id": "txn_123",
        "user_id": "user_456",
        "amount": 100.0,
        "avg_amount": 100.0,
        "location": "New York",
        "last_location": "New York",
        "history": ["2026-04-23T10:00:00"]
    }
    response = client.post("/analyze", json=txn)
    assert response.status_code == 200
    data = response.json()
    assert data["transaction_id"] == "txn_123"
    assert "risk_score" in data
    assert data["decision"] == "ALLOW"

def test_analyze_flow_block():
    txn = {
        "id": "txn_666",
        "user_id": "user_456",
        "amount": 5000.0, # High deviation (risk = 1.0)
        "avg_amount": 100.0,
        "location": "Mars", # Location mismatch (risk = 0.7)
        "last_location": "Earth",
        "history": ["t"] * 12 # High velocity (risk = 0.8)
    }
    response = client.post("/analyze", json=txn)
    assert response.status_code == 200
    data = response.json()
    assert data["risk_score"] > 75
    assert data["decision"] == "BLOCK"

def test_analyze_flow_otp():
    # Only geo and behavior risks are high, but velocity is normal:
    # velocity risk = 0.1, geo risk = 0.7, behavior risk = 1.0
    # weighted: 0.1 * 0.4 + 0.7 * 0.3 + 1.0 * 0.3 = 0.55 (55.0) -> OTP_REQUIRED
    txn = {
        "id": "txn_777",
        "user_id": "user_456",
        "amount": 5000.0,
        "avg_amount": 100.0,
        "location": "Mars",
        "last_location": "Earth",
        "history": ["t1", "t2"]
    }
    response = client.post("/analyze", json=txn)
    assert response.status_code == 200
    data = response.json()
    assert 50 <= data["risk_score"] < 75
    assert data["decision"] == "OTP_REQUIRED"

def test_analyze_flow_coords_distance():
    # Coords check: London to New York (approx 5570 km > 500 km) -> High Geo Risk (0.7)
    txn = {
        "id": "txn_888",
        "user_id": "user_456",
        "amount": 100.0,
        "avg_amount": 100.0,
        "location": {"lat": 51.5074, "lon": -0.1278}, # London
        "last_location": {"lat": 40.7128, "lon": -74.0060}, # New York
        "history": ["t1", "t2"]
    }
    response = client.post("/analyze", json=txn)
    assert response.status_code == 200
    data = response.json()
    # velocity: 0.1, behavior: 0.0, geo: 0.7
    # score: 0.1 * 0.4 + 0.0 * 0.3 + 0.7 * 0.3 = 0.25 (25.0) -> ALLOW
    assert data["risk_score"] == 25.0
    assert data["decision"] == "ALLOW"

