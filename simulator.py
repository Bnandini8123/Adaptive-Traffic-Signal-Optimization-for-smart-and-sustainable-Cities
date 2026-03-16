
import random
import time
from typing import Dict, List

class TrafficSimulator:
    def __init__(self):
        # Initial simulation state
        # Intersections: 1, 2, 3, 4
        self.intersections = {
            "INT-001": {"name": "North Ave & 1st St", "density": 0.2, "vehicles": 12, "signal": "GREEN", "timer": 30},
            "INT-002": {"name": "Main St & 2nd St", "density": 0.4, "vehicles": 25, "signal": "RED", "timer": 15},
            "INT-003": {"name": "Park Ave & 3rd St", "density": 0.1, "vehicles": 6, "signal": "GREEN", "timer": 20},
            "INT-004": {"name": "Broadway & 4th St", "density": 0.7, "vehicles": 45, "signal": "YELLOW", "timer": 5}
        }
        self.history = []

    def update(self):
        """Simulate a step in time (e.g., every few seconds)"""
        for intersect_id, data in self.intersections.items():
            # Randomly fluctuate traffic density
            change = random.uniform(-0.05, 0.08)
            data["density"] = max(0, min(1, data["density"] + change))
            
            # Update vehicle count based on density
            data["vehicles"] = int(data["density"] * 100)
            
            # Update timer
            data["timer"] -= 1
            if data["timer"] <= 0:
                # Cycle signal
                if data["signal"] == "GREEN":
                    data["signal"] = "YELLOW"
                    data["timer"] = 5
                elif data["signal"] == "YELLOW":
                    data["signal"] = "RED"
                    data["timer"] = 20
                else:
                    data["signal"] = "GREEN"
                    data["timer"] = 30 # Default, will be optimized
        
        # Save to history for prediction
        self.history.append({
            "timestamp": time.time(),
            "data": {k: v["vehicles"] for k, v in self.intersections.items()}
        })
        if len(self.history) > 100:
            self.history.pop(0)

    def get_state(self):
        return self.intersections

simulator = TrafficSimulator()
