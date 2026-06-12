# Agentic Fraud Detection Service

[![CI](https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPO_NAME/actions/workflows/ci.yml)

Real-time fraud scoring API with a modular agent architecture. Each fraud vector (Velocity, Geographic Distance, Spending Behavior) is evaluated by an autonomous agent. Results are aggregated using weighted scores and run through a decision engine.

---

## 🏗️ Architecture

```mermaid
graph TD
    Client -->|POST /analyze| API[FastAPI Wrapper]
    
    subgraph Agents [Autonomous Assessment Agents]
        API -->|Transaction Data| VA[VelocityAgent]
        API -->|Transaction Data| GA[GeoAgent]
        API -->|Transaction Data| BA[BehaviorAgent]
    end
    
    VA -->|Velocity Signal| RS[RiskScorer]
    GA -->|Geo Signal| RS
    BA -->|Behavior Signal| RS
    
    RS -->|Weighted Risk Score| DE[DecisionEngine]
    DE -->|Decision: ALLOW, OTP_REQUIRED, BLOCK| Client

    style VA fill:#e1f5fe,stroke:#0288d1,stroke-width:2px
    style GA fill:#efebe9,stroke:#5d4037,stroke-width:2px
    style BA fill:#e8f5e9,stroke:#388e3c,stroke-width:2px
    style RS fill:#fffde7,stroke:#fbc02d,stroke-width:2px
    style DE fill:#fbe9e7,stroke:#d84315,stroke-width:2px
```

---

## 🚦 Getting Started

### Local Development
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Docker
Run the service containerized:
```bash
docker-compose up --build
```

---

## 🛠️ API Usage

### 1. Health Check
* **Method**: `GET`
* **Path**: `/health`
* **curl**:
  ```bash
  curl -X GET http://127.0.0.1:8000/health
  ```

### 2. Analyze Transaction
* **Method**: `POST`
* **Path**: `/analyze`

#### Flow 1: ALLOW (Low Risk)
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "id": "txn_allow_01",
    "user_id": "usr_alpha",
    "amount": 100.0,
    "avg_amount": 100.0,
    "location": "New York",
    "last_location": "New York",
    "history": ["txn_1"]
  }'
```

#### Flow 2: OTP_REQUIRED (Medium Risk - Location mismatch & high deviation)
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "id": "txn_otp_02",
    "user_id": "usr_alpha",
    "amount": 5000.0,
    "avg_amount": 100.0,
    "location": "London",
    "last_location": "New York",
    "history": ["txn_1", "txn_2"]
  }'
```

#### Flow 3: BLOCK (High Risk - Velocity, Geo, and Behavior all triggered)
```bash
curl -X POST http://127.0.0.1:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "id": "txn_block_03",
    "user_id": "usr_alpha",
    "amount": 9500.0,
    "avg_amount": 100.0,
    "location": "London",
    "last_location": "New York",
    "history": ["txn_1", "txn_2", "txn_3", "txn_4", "txn_5", "txn_6", "txn_7", "txn_8", "txn_9", "txn_10"]
  }'
```
