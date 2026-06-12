# app/agents/geo.py

import math
from app.core.config import settings

class GeoAgent:
    def _get_coordinates(self, loc):
        if isinstance(loc, dict):
            return loc.get("lat"), loc.get("lon")
        if hasattr(loc, "lat") and hasattr(loc, "lon"):
            return loc.lat, loc.lon
        return None

    def _calculate_distance(self, loc1, loc2):
        coords1 = self._get_coordinates(loc1)
        coords2 = self._get_coordinates(loc2)
        
        if coords1 and coords2:
            lat1, lon1 = coords1
            lat2, lon2 = coords2
            R = 6371.0  # Radius of Earth in km
            dlat = math.radians(lat2 - lat1)
            dlon = math.radians(lon2 - lon1)
            a = (math.sin(dlat / 2)**2 + 
                 math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2)
            c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
            return R * c
        
        # Fallback to string comparison
        str1 = str(loc1) if loc1 is not None else ""
        str2 = str(loc2) if loc2 is not None else ""
        if str1 == str2:
            return 0.0
        return float("inf")

    def run(self, transaction):
        current_location = transaction.get("location")
        last_location = transaction.get("last_location")
        
        if last_location is None:
            return {"name": "geo", "risk": 0.5, "reason": "No previous location history"}
            
        distance = self._calculate_distance(current_location, last_location)
        if distance > settings.GEO_MAX_DISTANCE_KM:
            return {"name": "geo", "risk": 0.7, "reason": f"Location mismatch detected: distance is {distance:.2f} km"}
        return {"name": "geo", "risk": 0.1, "reason": "Location consistent"}

