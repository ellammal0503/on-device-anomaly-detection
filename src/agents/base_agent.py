class BaseAgent:
    """Abstract base class for all agents."""
    def __init__(self, name):
        self.name = name

    def extract_features(self, events):
        raise NotImplementedError

    def score(self, features):
        raise NotImplementedError
