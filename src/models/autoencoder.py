import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models

class AutoencoderModel:
    def __init__(self, input_dim):
        self.input_dim = input_dim
        inp = layers.Input(shape=(input_dim,))
        x = layers.Dense(8, activation="relu")(inp)
        latent = layers.Dense(4, activation="relu")(x)
        x = layers.Dense(8, activation="relu")(latent)
        out = layers.Dense(input_dim, activation="linear")(x)
        self.model = models.Model(inp, out)
        self.model.compile(optimizer="adam", loss="mse")

    def train(self, X):
        X = np.array(X)
        self.model.fit(X, X, epochs=5, batch_size=8, verbose=0)

    def score(self, X):
        X = np.array(X)
        recon = self.model.predict(X, verbose=0)
        errors = np.mean((X - recon) ** 2, axis=1)
        return errors
