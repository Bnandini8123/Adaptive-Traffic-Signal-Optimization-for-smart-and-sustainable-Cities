
class SignalOptimizer:
    def __init__(self):
        self.min_green = 10
        self.max_green = 60

    def optimize(self, intersections: dict):
        """
        Adjust green signal duration based on traffic density.
        """
        for intersect_id, data in intersections.items():
            if data["signal"] == "GREEN" and data["timer"] < 5:
                # If traffic is heavy, extend green light
                if data["density"] > 0.7:
                    data["timer"] = min(self.max_green, data["timer"] + 20)
                elif data["density"] > 0.4:
                    data["timer"] = min(self.max_green, data["timer"] + 10)
                # If traffic is light, we don't extend, let it cycle normally
        
        return intersections

optimizer = SignalOptimizer()
