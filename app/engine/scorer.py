# app/engine/scorer.py

from app.core.config import settings

class RiskScorer:
    def combine(self, results):
        """
        results = list of agent outputs: [{"name": "...", "risk": 0.8, "reason": "..."}, ...]
        """
        if not results:
            return {"score": 0.0, "reasons": ["No analysis signals"]}

        weight_map = {
            "velocity": settings.WEIGHT_VELOCITY,
            "geo": settings.WEIGHT_GEO,
            "behavior": settings.WEIGHT_BEHAVIOR
        }

        weighted_risk_sum = 0.0
        total_weight = 0.0
        
        for r in results:
            name = r.get("name")
            risk = r.get("risk", 0.0)
            weight = weight_map.get(name, 1.0 / len(results))
            
            weighted_risk_sum += risk * weight
            total_weight += weight

        score = (weighted_risk_sum / total_weight) if total_weight > 0.0 else 0.0
        reasons = [r["reason"] for r in results if r.get("risk", 0.0) > 0.5] # only show risky reasons

        if not reasons:
            reasons = ["Normal signals across all monitors"]

        return {
            "score": round(score * 100, 2),
            "reasons": reasons
        }
