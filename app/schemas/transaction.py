# app/schemas/transaction.py

from pydantic import BaseModel
from typing import List, Union, Dict, Optional

class Coordinates(BaseModel):
    lat: float
    lon: float

class Transaction(BaseModel):
    id: str
    user_id: str
    amount: float
    avg_amount: Optional[float] = None
    location: Union[str, Coordinates, Dict[str, float]]
    last_location: Optional[Union[str, Coordinates, Dict[str, float]]] = None
    history: List[str] = []
