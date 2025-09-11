import numpy as np

def extract_touch_features(event):
    # Example: [avg pressure, duration, velocity]
    return np.array([
        np.mean(event.get("pressure", [0])),
        np.mean(event.get("duration", [0])),
        np.mean(event.get("velocity", [0]))
    ])

def extract_typing_features(event):
    # Example: [avg latency, std latency, hold time, speed, burstiness]
    return np.array([
        np.mean(event.get("latency", [0])),
        np.std(event.get("latency", [0])),
        np.mean(event.get("hold", [0])),
        np.mean(event.get("speed", [0])),
        len(event.get("latency", [0]))  # proxy for burst length
    ])

def extract_app_features(event):
    # Example: [session length, num apps, transitions]
    return np.array([
        event.get("session_len", 0),
        event.get("num_apps", 0),
        event.get("transitions", 0)
    ])
