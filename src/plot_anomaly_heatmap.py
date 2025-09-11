import json
import numpy as np
import matplotlib.pyplot as plt

# --- Load anomalies and events ---
ANOMALY_FILE = "../data/anomalies.json"
EVENTS_FILE = "../data/events.json"

with open(ANOMALY_FILE, "r") as f:
    anomalies = json.load(f)

with open(EVENTS_FILE, "r") as f:
    events = json.load(f)

num_events = len(events)
agents = ["touch", "typing", "app", "movement"]

# --- Prepare heatmap data ---
# Initialize with 0 (normal)
heatmap = np.zeros((len(agents), num_events))

# Fill heatmap: 1 if anomaly detected
for anomaly in anomalies:
    idx = anomaly["event_index"] - 1  # convert to 0-based index
    for agent in anomaly["fraud_labels"]:
        agent_idx = agents.index(agent)
        heatmap[agent_idx, idx] = 1

# --- Plot heatmap ---
plt.figure(figsize=(15, 4))
plt.imshow(heatmap, cmap="Reds", aspect="auto")
plt.colorbar(label="Anomaly Detected (1 = Yes, 0 = No)")
plt.yticks(np.arange(len(agents)), agents)
plt.xticks(np.arange(num_events), np.arange(1, num_events + 1))
plt.xlabel("Event Index")
plt.title("Anomaly Detection Heatmap per Agent")
plt.grid(False)
plt.tight_layout()
plt.show()
