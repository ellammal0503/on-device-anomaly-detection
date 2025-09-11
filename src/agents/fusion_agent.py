import numpy as np

class FusionAgent:
    def __init__(self, weights=None):
        # Default equal weights
        self.weights = weights or {"touch": 1.0, "typing": 1.0, "app": 1.0}

    def fuse(self, scores):
        """Fuse modality scores into a single anomaly score."""
        weighted_scores = [self.weights[k] * v for k, v in scores.items()]
        return np.mean(weighted_scores)
