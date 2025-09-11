import json
import matplotlib.pyplot as plt
import numpy as np

# --- Load anomalies and events ---
ANOMALY_FILE = "../data/anomalies.json"
EVENTS_FILE = "../data/events.json"

with open(ANOMALY_FILE, "r") as f:
    anomalies = json.load(f)

with open(EVENTS_FILE, "r") as f:
    events = json.load(f)

num_events = len(events)

# --- Prepare scores and flags ---
scores_touch = []
scores_typing = []
scores_app = []
scores_movement = []
anomaly_flags = []

# Map event index to anomaly labels
anomaly_map = {a["event_index"]: a["fraud_labels"] for a in anomalies}

for idx in range(1, num_events + 1):
    labels = anomaly_map.get(idx, [])
    anomaly_flags.append(labels)
    # Set dummy numeric score for visualization (-1 if anomaly, 0 otherwise)
    scores_touch.append(-1 if "touch" in labels else 0)
    scores_typing.append(-1 if "typing" in labels else 0)
    scores_app.append(-1 if "app" in labels else 0)
    scores_movement.append(-1 if "movement" in labels else 0)

x = np.arange(1, num_events + 1)

# --- Plot ---
plt.figure(figsize=(15, 5))
plt.plot(x, scores_touch, 'o-', label='Touch', color='red')
plt.plot(x, scores_typing, 's-', label='Typing', color='blue')
plt.plot(x, scores_app, '^-', label='App', color='green')
plt.plot(x, scores_movement, 'x-', label='Movement', color='purple')

plt.title("Anomalies Detected per Event")
plt.xlabel("Event Index")
plt.ylabel("Anomaly Flag (-1 = Anomaly, 0 = Normal)")
plt.xticks(x)
plt.yticks([-1, 0], ["Anomaly", "Normal"])
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()
