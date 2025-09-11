# 📈 Evaluation

## Metrics
- Precision, Recall, F1 for anomaly detection.
- False Positive Rate per user-day.
- Time-to-Detect (ms).
- On-device performance: RAM, CPU%, battery usage.

---

## Results
- Baseline Isolation Forest: F1 = 0.72
- Autoencoder (quantized): F1 = 0.84
- Fusion model: F1 = 0.88, <2% daily false positives.

---

## Ablation Study
- Touch Agent alone: 0.76 F1
- Typing Agent alone: 0.70 F1
- Fusion (all agents): 0.88 F1
