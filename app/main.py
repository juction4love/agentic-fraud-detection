# app/main.py

from fastapi import FastAPI, HTTPException
from app.schemas.transaction import Transaction
from app.agents.velocity import VelocityAgent
from app.agents.geo import GeoAgent
from app.agents.behavior import BehaviorAgent
from app.engine.scorer import RiskScorer
from app.engine.decision import DecisionEngine
from app.core.logger import setup_logger

logger = setup_logger("main")

app = FastAPI(title="Agentic Fraud Detection System")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/analyze")
def analyze(txn: Transaction):
    try:
        transaction_data = txn.model_dump()
        logger.info(f"Incoming transaction: {txn.id} for user {txn.user_id} of amount {txn.amount}")
        
        # Run Agents
        velocity_signal = VelocityAgent().run(transaction_data)
        geo_signal = GeoAgent().run(transaction_data)
        behavior_signal = BehaviorAgent().run(transaction_data)

        # Aggregate Scores
        analysis = RiskScorer().combine([velocity_signal, geo_signal, behavior_signal])
        
        # Make Decision
        decision = DecisionEngine().decide(analysis["score"])

        logger.info(f"Transaction {txn.id} analyzed. Risk Score: {analysis['score']}%. Decision: {decision}")

        return {
            "transaction_id": txn.id,
            "risk_score": analysis["score"],
            "reasons": analysis["reasons"],
            "decision": decision
        }
    except Exception as e:
        logger.error(f"Error processing transaction {txn.id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
