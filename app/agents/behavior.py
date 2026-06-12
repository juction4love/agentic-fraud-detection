# app/agents/behavior.py

class BehaviorAgent:
    def run(self, transaction):
        amount = transaction.get("amount", 0)
        avg_amount = transaction.get("avg_amount")
        
        if avg_amount is None or avg_amount < 0.01:
            risk = 0.5
            reason = "No transaction history for behavioral profiling"
        else:
            deviation = abs(amount - avg_amount) / avg_amount
            risk = min(1.0, deviation / 5.0)
            reason = "Unusual spending behavior" if risk > 0.5 else "Normal behavior"
            
        return {"name": "behavior", "risk": risk, "reason": reason}

