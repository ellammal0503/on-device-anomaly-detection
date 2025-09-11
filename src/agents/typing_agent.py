import numpy as np
from sklearn.preprocessing import StandardScaler

class TypingAgent:
    def __init__(self):
        self.scaler = StandardScaler()
        self.threshold = None

    def train(self, normal_data):
        X = []
        for event in normal_data:
            numeric_values = [v for v in event.values() if isinstance(v, (int, float))]
            if numeric_values:
                X.append(numeric_values)
        if not X:
            raise ValueError("No numeric typing events found in training data!")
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
        if "typing" not in event:
            return

        x = [list(event["typing"].values())]
        self.scaler.partial_fit(x)

        old_scores = [self.score({"typing": v}) for v in getattr(self, "_history", [])]
        old_scores.append(float(np.mean(self.scaler.transform(x))))
        self._history = getattr(self, "_history", []) + [event["typing"]]
        self.threshold = np.mean(old_scores) - np.std(old_scores)
