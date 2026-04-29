# AI-Assisted Cardiac Dispatch System — Model Architecture & Working

## Overview

This document explains how the machine learning models in the cardiac dispatch system work in detail. The system is designed to assist in detecting and routing time-critical cardiac conditions such as myocardial infarction and arrhythmias.

The architecture follows a **hybrid approach**:

* Deep learning → signal understanding (ECG)
* Gradient boosting → structured decision making
* Transformers → language understanding
* Rule-based logic → safety and constraints

---

# 1. Risk Classification Model

## Purpose

Predict probability of:

* Myocardial Infarction (heart attack)
* Arrhythmia

---

## A. ECG Model (1D CNN)

### Input

```
Shape: (12 leads, N time steps)
```

---

### How it Works

#### Step 1: Convolution

* Slides filters across ECG signal
* Detects patterns like ST elevation and irregular rhythms

```
Conv1D(kernel_size=5)
```

---

#### Step 2: Activation (ReLU)

```
ReLU(x) = max(0, x)
```

* Removes noise
* Keeps important signals

---

#### Step 3: Pooling

```
MaxPool1D
```

* Reduces signal size
* Keeps strongest features

Example:

```
[0.1, 0.9, 0.2] → 0.9
```

---

#### Step 4: Flattening

```
(Channels × Length) → Feature Vector
```

---

#### Step 5: Fully Connected Layer

```
y = Wx + b
```

---

#### Step 6: Sigmoid Output

```
sigmoid(x) → probability (0–1)
```

Example:

```
0.87 → high risk
```

---

## B. Tabular Model (XGBoost)

### Input

* Age
* Blood pressure
* Heart rate
* Risk factors

---

### How it Works

Uses decision trees:

```
IF age > 60 → higher risk
ELSE → evaluate next feature
```

---

### Boosting Process

* Multiple trees built sequentially
* Each tree corrects previous errors

Example:

```
Tree 1 → 0.6
Tree 2 → +0.1
Tree 3 → +0.05
Final → 0.75
```

---

## C. Fusion Layer

Combine ECG + tabular data:

```
combined = concat(ecg_features, clinical_features)
```

Final prediction:

```
Dense Layer → Risk Score
```

---

# 2. Time-to-Treatment Prediction Model

## Purpose

Predict:

```
Total Time = travel + waiting + treatment delay
```

---

## Model Type

XGBoost Regression

---

## Inputs

* Distance to hospital
* Traffic conditions
* Time of day
* Hospital load

---

## Example Logic

```
IF distance < 5 km → 10 min
IF hospital busy → +15 min
IF night → -5 min
```

---

## Output

```
Predicted time = 28 minutes
```

---

# 3. NLP Model (Transformer)

## Purpose

Convert symptoms → structured data

---

## Steps

### Tokenization

```
"chest pain radiating arm"
→ ["chest", "pain", "radiating", "arm"]
```

---

### Embedding

Each word → vector representation

---

### Attention Mechanism

* Identifies important relationships between words
* Example: "radiating" + "pain" → high cardiac relevance

---

### Output

```
{
  "chest_pain": true,
  "cardiac_risk": "high"
}
```

---

# 4. Dispatch Optimization Model

## Purpose

Rank hospital or care options

---

## Inputs

* Risk score
* Time-to-treatment
* Capacity
* Specialist availability

---

## Output

```
Hospital A → 0.91
Hospital B → 0.82
```

---

## Important

* This model only ranks options
* Final decision is controlled by rules

---

# 5. Load Prediction Model

## Purpose

Predict hospital congestion

---

## Approaches

### XGBoost

* Uses structured historical data

### LSTM (advanced)

* Learns time-based patterns

Example:

```
Morning → high load
Afternoon → moderate
Night → low
```

---

# 6. Anomaly Detection Model

## Purpose

Detect unusual patterns

---

## Autoencoder Process

### Step 1: Compress

```
ECG → compressed representation
```

### Step 2: Reconstruct

```
Rebuild ECG
```

---

### Key Idea

If reconstruction error is high:

```
→ anomaly detected
```

---

# 7. End-to-End Flow

```
1. ECG → CNN → feature extraction
2. Clinical data → XGBoost
3. Combine → risk score

4. Time model → delay prediction
5. NLP → symptom extraction

6. Dispatch model → ranking
7. Rules → safety enforcement

8. Output → recommendation
```

---

# 8. System Roles Summary

| Component   | Role                     |
| ----------- | ------------------------ |
| CNN         | Signal pattern detection |
| XGBoost     | Structured predictions   |
| Transformer | Language understanding   |
| Regression  | Time prediction          |
| Rules       | Safety enforcement       |

---

# Final Summary

This system is a **hybrid intelligence platform** where:

* AI detects patterns and predicts outcomes
* Rules ensure safety and compliance
* Humans remain in the loop for final decisions

---
