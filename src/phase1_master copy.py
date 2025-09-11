import json
from agents.touch_agent import TouchAgent
from agents.typing_agent import TypingAgent
from agents.app_usage_agent import AppUsageAgent
from agents.movement_agent import MovementAgent

# --- File paths ---
EVENTS_FILE = "../data/events.json"
NORMAL_TOUCH_FILE = "../data/normal_touch_events.json"
NORMAL_TYPING_FILE = "../data/normal_typing_events.json"
NORMAL_APP_FILE = "../data/normal_app_events.json"
NORMAL_MOVEMENT_FILE = "../data/normal_movement_events.json"
ANOMALY_FILE = "../data/anomalies.json"

# --- Load events ---
print("📂 Loading data...")
with open(EVENTS_FILE, "r") as f:
    events = json.load(f)

with open(NORMAL_TOUCH_FILE, "r") as f:
    normal_touch_events = json.load(f)
with open(NORMAL_TYPING_FILE, "r") as f:
    normal_typing_events = json.load(f)
with open(NORMAL_APP_FILE, "r") as f:
    normal_app_events = json.load(f)
with open(NORMAL_MOVEMENT_FILE, "r") as f:
    normal_movement_events = json.load(f)

print(f"   • Touch normal: {len(normal_touch_events)}")
print(f"   • Typing normal: {len(normal_typing_events)}")
print(f"   • App normal: {len(normal_app_events)}")
print(f"   • Movement normal: {len(normal_movement_events)}")
print(f"   • Test events: {len(events)}\n")

# --- Initialize and train agents ---
agents = {
    "touch": TouchAgent(),
    "typing": TypingAgent(),
    "app": AppUsageAgent(),
    "movement": MovementAgent()
}

normal_data_map = {
    "touch": normal_touch_events,
    "typing": normal_typing_events,
    "app": normal_app_events,
    "movement": normal_movement_events
}

for key, agent in agents.items():
    agent.train(normal_data_map[key])
print("✅ All agents trained successfully\n")

# --- Process events ---
anomaly_count = 0
anomalies_list = []

for idx, event in enumerate(events, 1):
    scores = {key: agent.score(event[f"{key}_features"]) 
              for key, agent in agents.items()}

    fraud_labels = [key for key, agent in agents.items()
                    if agent.is_anomaly(event[f"{key}_features"])]

    if fraud_labels:
        anomaly_count += 1
        anomalies_list.append({
            "event_index": idx,
            "scores": scores,
            "fraud_labels": fraud_labels,
            "event": event
        })

    print(f"Event {idx} | scores = {scores} | fraud_labels = {fraud_labels}")

# --- Summary ---
print(f"\n📊 Total events: {len(events)}")
print(f"🚨 Anomalies detected: {anomaly_count}")

# --- Save anomalies to JSON ---
with open(ANOMALY_FILE, "w") as f:
    json.dump(anomalies_list, f, indent=2)

print(f"💾 Anomalies saved to {ANOMALY_FILE}")
