
import pandas as pd
from typing import Dict, List

class CongestionPredictor:
    def __init__(self):
        pass

    def predict(self, history: List[Dict]) -> Dict[str, str]:
        """
        Predict congestion levels for the next 20 minutes.
        Returns a mapping of intersection ID to predicted status.
        """
        predictions = {}
        if len(history) < 5:
            return {k: "STABLE" for k in ["INT-001", "INT-002", "INT-003", "INT-004"]}

        # Simple trend analysis
        # Convert history to a DataFrame for analysis
        df = pd.DataFrame([h["data"] for h in history])
        trends = df.pct_change().iloc[-3:].mean() # Average of last 3 changes

        for intersect_id, trend in trends.items():
            current_count = df[intersect_id].iloc[-1]
            # Predict count in 20 steps (simulating 20 minutes)
            # Future = Current * (1 + Trend)^Steps
            predicted_count = current_count * (1 + trend * 10) # Scaling factor for demo
            
            if predicted_count > 80:
                predictions[intersect_id] = "CRITICAL"
            elif predicted_count > 50:
                predictions[intersect_id] = "HIGH"
            else:
                predictions[intersect_id] = "NORMAL"
        
        return predictions

predictor = CongestionPredictor()
