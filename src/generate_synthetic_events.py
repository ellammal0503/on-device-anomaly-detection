import json
import random

OUTPUT_FILE = "../data/events.json"
NORMAL_TOUCH_FILE = "../data/normal_touch_events.json"
NORMAL_TYPING_FILE = "../data/normal_typing_events.json"
NORMAL_APP_FILE = "../data/normal_app_events.json"
NORMAL_MOVEMENT_FILE = "../data/normal_movement_events.json"

NUM_EVENTS = 50

APPS = ["YouTube", "WhatsApp", "Instagram", "Gmail", "Maps", "unknown"]
KEYS = list("abcdefghijklmnopqrstuvwxyz")

def generate_event():
    return {
        "touch_features": {
            "x": random.randint(0, 1080),
            "y": random.randint(0, 1920),
            "pressure": round(random.uniform(0.1, 1.0), 3)
        },
        "typing_features": {
            "key": random.choice(KEYS),
            "duration": round(random.uniform(0.05, 0.5), 3),
            "interval": round(random.uniform(0.05, 0.5), 3)
        },
        "app_features": {
            "app_name": random.choice(APPS),
            "duration": random.randint(1, 300)  # seconds
        },
        "movement_features": {
            "dx": random.uniform(-5, 5),
            "dy": random.uniform(-5, 5),
            "dt": random.uniform(0.01, 1.0)
        }
    }

def main():
    events = [generate_event() for _ in range(NUM_EVENTS)]

    # Split into normal subsets for training
    normal_touch = [e["touch_features"] for e in events]
    normal_typing = [e["typing_features"] for e in events]
    normal_app = [e["app_features"] for e in events]
    normal_movement = [e["movement_features"] for e in events]

    with open(OUTPUT_FILE, "w") as f:
        json.dump(events, f, indent=2)

    with open(NORMAL_TOUCH_FILE, "w") as f:
        json.dump(normal_touch, f, indent=2)
    with open(NORMAL_TYPING_FILE, "w") as f:
        json.dump(normal_typing, f, indent=2)
    with open(NORMAL_APP_FILE, "w") as f:
        json.dump(normal_app, f, indent=2)
    with open(NORMAL_MOVEMENT_FILE, "w") as f:
        json.dump(normal_movement, f, indent=2)

    print(f"✅ Synthetic {NUM_EVENTS} events saved to {OUTPUT_FILE}")
    print("   • Normal subsets saved for each agent.")

if __name__ == "__main__":
    main()
