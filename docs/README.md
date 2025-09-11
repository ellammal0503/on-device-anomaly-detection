# On-Device Multi-Agent System for Behavior-Based Anomaly & Fraud Detection

## 📌 Problem Statement
A **multi-agent system** that runs fully on-device, continuously learning and modeling user behaviour patterns to detect anomalies or potential fraud in real-time, without sending sensitive data to external servers.  

The system monitors behaviour signals like:
- Touch patterns
- Typing rhythm
- App usage sequences
- Device motion

It builds a local model of “normal” behaviour and raises alerts when anomalies are detected (e.g., unauthorized access, bot-like behaviour, spoofing).

---

## 🎯 Objectives
- Privacy-preserving anomaly detection (local-only, no raw data exfiltration).
- Modular **multi-agent architecture** for sensing, modeling, fusion, and response.
- Real-time inference on constrained devices (smartphones).
- Continual learning to adapt to user drift while preventing attacker adaptation.
- UX-friendly: low false positives, explainable alerts.

---

## 🚀 Key Features
- On-device lightweight ML models (quantized autoencoders, one-class models).
- Sensor-specific agents (touch, typing, motion, app usage).
- Fusion agent to combine anomaly scores across modalities.
- Incremental learning agent for continual adaptation.
- Policy agent for graded responses (logging → step-up auth → blocking).

---

## 📂 Repo Structure
on-device-anomaly-detection/
│
├── docs/ # Documentation (this folder)
├── src/ # Source code (agents, models, utils)
├── models/ # Placeholder for Hugging Face links
├── datasets/ # Placeholder for dataset links
└── LICENSE


---

## 🏗️ How to Run
```bash
cd src
pip install -r requirements.txt
python main.py
