# app/engine/decision.py

from app.core.config import settings

class DecisionEngine:
    def decide(self, score):
        if score < settings.DECISION_OTP_THRESHOLD:
            return "ALLOW"
        elif score < settings.DECISION_FRAUD_THRESHOLD:
            return "OTP_REQUIRED"
        else:
            return "BLOCK"
