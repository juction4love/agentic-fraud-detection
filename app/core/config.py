import os

class Settings:
    # Thresholds
    VELOCITY_TXN_PER_HOUR = 10
    VELOCITY_AMOUNT_PER_HOUR = 5000.0
    
    GEO_MAX_DISTANCE_KM = 500.0
    
    MODEL_CONTAMINATION = 0.05
    
    DECISION_FRAUD_THRESHOLD = 75.0
    DECISION_OTP_THRESHOLD = 50.0
    
    # Weights
    WEIGHT_VELOCITY = 0.4
    WEIGHT_GEO = 0.3
    WEIGHT_BEHAVIOR = 0.3

settings = Settings()
