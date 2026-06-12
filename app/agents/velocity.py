# app/agents/velocity.py

from app.core.config import settings

class VelocityAgent:
    def __init__(self):
        self.window_limit = settings.VELOCITY_TXN_PER_HOUR

    def run(self, transaction):
        history = transaction.get("history", [])
        if len(history) >= self.window_limit:
            return {"name": "velocity", "risk": 0.8, "reason": "High transaction velocity"}
        return {"name": "velocity", "risk": 0.1, "reason": "Normal velocity"}

