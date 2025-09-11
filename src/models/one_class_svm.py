# src/models/one_class_svm.py
from sklearn.svm import OneClassSVM

class OneClassSVMModel:
    def __init__(self, nu=0.1, kernel="rbf", gamma="scale"):
        self.model = OneClassSVM(nu=nu, kernel=kernel, gamma=gamma)

    def train(self, X):
        self.model.fit(X)

    def score(self, X):
        # Higher = more anomaly-like
        return -self.model.decision_function(X)
