import numpy as np

def generate_touch_event(anomalous=False):
    if anomalous:
        return {"pressure": [5], "duration": [200], "velocity": [10]}
    return {"pressure": [1], "duration": [50], "velocity": [2]}

def generate_typing_event(anomalous=False):
    if anomalous:
        return {"latency": np.random.normal(300, 50, 10),
                "hold": np.random.normal(200, 30, 10),
                "speed": [1]}
    return {"latency": np.random.normal(120, 20, 10),
            "hold": np.random.normal(80, 10, 10),
            "speed": [3]}

def generate_app_event(anomalous=False):
    if anomalous:
        return {"session_len": 600, "num_apps": 10, "transitions": 20}
    return {"session_len": 120, "num_apps": 3, "transitions": 5}
