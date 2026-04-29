AI-Assisted Cardiac Dispatch System — Model Architecture & Working
Overview
![alt text](image.png)


This document explains how the machine learning models in the cardiac dispatch system work in detail. The system is designed to assist in detecting and routing time-critical cardiac conditions such as myocardial infarction and arrhythmias.

The architecture follows a hybrid approach:

Deep learning → signal understanding (ECG)
Gradient boosting → structured decision making
Transformers → language understanding
Rule-based logic → safety and constraints# 🧠 Hybrid Healthcare Intelligence System

## 1) Risk Classification Model (ECG + Clinical Data)

### 🔬 A) ECG Model (1D CNN)

**Input**
- Raw ECG signal  
- Shape: (12 leads, 5000 time steps)

**How it works**
1. Convolution (Conv1D)
   - Detects patterns like ST elevation and arrhythmias
2. Activation (ReLU)
   - Keeps important signals, removes noise
3. Pooling (MaxPool1D)
   - Reduces size, keeps strongest features
4. Flattening
   - Converts to vector
5. Fully Connected Layer
   - Combines features
6. Sigmoid Output
   - Outputs probability (0–1)

**What it learns**
- ECG wave shapes
- Timing between beats
- Subtle abnormalities

---

### 📊 B) Tabular Model (XGBoost)

**Inputs**
- Age, blood pressure, heart rate, etc.

**How it works**
- Uses decision trees
- Boosting improves predictions iteratively

**Example**
- Tree 1 → 0.6  
- Tree 2 → +0.1  
- Tree 3 → +0.05  
- Final → 0.75

---

### 🔗 C) Fusion Layer

- Combines ECG + clinical features  
- Uses dense layers to produce final risk score

---

## 2) Time-to-Treatment Model (XGBoost Regression)

**Goal**
- Predict total treatment time

**Factors**
- Distance
- Hospital load
- Time of day

**Output**
- Example: 28 minutes

---

## 3) NLP Model (Transformer)

**Steps**
1. Tokenization  
2. Embedding  
3. Attention mechanism  
4. Classification  

**Example Output**
- chest_pain = true  
- cardiac_risk = high  

---

## 4) Dispatch Optimization Model

**Goal**
- Rank hospitals

**Inputs**
- Risk score  
- Time  
- Capacity  

**Output**
- Ranked options

---

## 5) Load Prediction Model

**Approaches**
- XGBoost (simple)
- LSTM (sequence learning)

---

## 6) Anomaly Detection (Autoencoder)

**Steps**
1. Compress ECG  
2. Reconstruct ECG  

**Key Idea**
- Poor reconstruction = anomaly

---

## 🔄 System Flow

1. ECG → CNN  
2. Clinical → XGBoost  
3. Fusion → Risk score  
4. Time model → Delay  
5. NLP → Symptoms  
6. Dispatch → Ranking  
7. Rules → Safety  
8. Output → Recommendation  

---

## 🧠 Big Picture

| Model        | Role                     |
|-------------|--------------------------|
| CNN         | Signal understanding     |
| XGBoost     | Structured prediction    |
| Transformer | Language understanding   |
| Regression  | Time prediction          |
| Rules       | Safety enforcement       |

---

## ✅ Final Takeaway

- Deep Learning → pattern recognition  
- XGBoost → decision logic  
- Rules → safety  

**Together: Hybrid Intelligence System for Healthcare**
