import numpy as np
from sklearn.preprocessing import StandardScaler

class TouchAgent:
    def __init__(self):
        self.scaler = StandardScaler()
        self.threshold = None

    def train(self, normal_data):
        # Keep only numeric values
        X = []
        for event in normal_data:
            numeric_values = [v for v in event.values() if isinstance(v, (int, float))]
            if numeric_values:
                X.append(numeric_values)
        if not X:
            raise ValueError("No numeric touch events found in training data!")
        X = np.array(X)
        self.scaler.fit(X)
        scores = [self.score(event) for event in normal_data]
        self.threshold = float(np.mean(scores) - np.std(scores))

    def score(self, event):
        numeric_values = [v for v in event.values() if isinstance(v, (int, float))]
        if not numeric_values:
            return 0.0
        x = np.array(numeric_values).reshape(1, -1)
        x_scaled = self.scaler.transform(x)
        return float(np.mean(x_scaled))

    def is_anomaly(self, event):
        if self.threshold is None:
            raise ValueError("Call train() before checking anomalies!")
        return self.score(event) < self.threshold
    
    
    def update(self, event):
        """Incrementally update scaler and threshold with a new normal event"""
        if "touch" not in event:
            return

        x = [list(event["touch"].values())]
        # Update scaler incrementally using partial_fit
        self.scaler.partial_fit(x)
        
        # Update threshold: mean - std of scores including the new event
        old_scores = [self.score({"touch": v}) for v in getattr(self, "_history", [])]
        old_scores.append(float(np.mean(self.scaler.transform(x))))
        self._history = getattr(self, "_history", []) + [event["touch"]]
        self.threshold = np.mean(old_scores) - np.std(old_scores)
    

