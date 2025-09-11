
---

## 📂 `docs/architecture.md`

```markdown
# 🏛️ System Architecture

## Overview
The system is composed of **specialized agents** that collaborate to detect anomalies in user behaviour in real time.

## Agents
1. **Sensor Agents**
   - Touch Agent: collects aggregated features from touch events.
   - Typing Agent: keystroke timing statistics (latency, hold time).
   - App Usage Agent: transition graphs and session stats.
   - Motion Agent: accelerometer/gyro unlock patterns.

2. **Feature Agent**
   - Extracts compact embeddings/statistics.
   - Applies hashing/compression for privacy.

3. **Model Agents**
   - Each modality has its own anomaly detection model.
   - Models include Autoencoders, Isolation Forest, Markov Chains.

4. **Fusion Agent**
   - Combines modality scores into a global anomaly score.
   - Uses weighted or logistic fusion.

5. **Policy Agent**
   - Maps anomalies → responses:
     - Low = log
     - Medium = step-up authentication
     - High = block/lock

6. **Learning Agent**
   - Handles incremental updates and drift adaptation.
   - Manages exemplar buffers and conservative retraining.

---

## Data Flow Diagram
[Sensors] → [Feature Extraction] → [Model Agents] → [Fusion Agent] → [Policy Agent]

---

## Deployment
- Optimized using **TensorFlow Lite** for NN models.
- Scheduled updates during idle/charging for efficiency.
- Secure storage of models and exemplars.