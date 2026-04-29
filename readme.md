# AI-Assisted Cardiac Dispatch & Specialist Routing System

## Overview

This system is an AI-assisted cardiac triage and dispatch platform designed to:

* Process edge-generated patient data (ECG, vitals, symptoms)
* Classify cardiac risk in real time
* Route cases to appropriate facilities and specialists
* Provide transparent, safe recommendations to dispatchers and families

The system is **decision-support only**, not autonomous. Human oversight is required at all critical steps.

---

## Core Principles

* Safety-first (clinical constraints override all optimization)
* Human-in-the-loop decision making
* Explainability and auditability
* Real-time responsiveness (edge + low-latency systems)
* Regulatory-aware design

---

## High-Level Architecture

```
[ Edge Devices ]
   ↓
[ Ingestion API ]
   ↓
[ Risk Classification Service ]
   ↓
[ Dispatch Decision Engine ]
   ↓
 ┌───────────────┬────────────────┐
 ↓               ↓                ↓
[ Dispatcher UI ] [ Hospital सिस्टम ] [ Family Interface ]
```

---

## Components

### 1. Edge Layer

**Sources:**

* ECG devices
* Wearables
* Ambulance systems
* Remote monitoring tools

**Data Captured:**

* ECG streams
* Heart rate, BP, SpO2
* Symptoms (structured/unstructured)
* Patient metadata

---

### 2. Ingestion API

**Responsibilities:**

* Receive real-time data from edge
* Validate and normalize inputs
* Convert to interoperable format (FHIR-compatible)

**Endpoints:**

```
POST /ingest/vitals
POST /ingest/ecg
POST /ingest/symptoms
```

---

### 3. Risk Classification Service

**Purpose:**

* Estimate probability of cardiac events
* Assign urgency level

**Inputs:**

* Vitals
* ECG signals
* Symptoms
* Patient history

**Outputs:**

```
{
  "risk_score": 0.87,
  "condition": "suspected_MI",
  "urgency": "critical",
  "confidence": 0.92
}
```

---

### 4. Dispatch Decision Engine

#### Step 1: Clinical Filtering

* Match required specialty (e.g., cardiology)
* Filter capable facilities (e.g., PCI-capable)
* Ensure availability (on-call teams)

#### Step 2: Scoring & Ranking

**Clinical Priority (dominant):**

* Critical / Urgent / Standard

**Operational Factors:**

* Time-to-treatment
* Travel time
* Facility load
* Specialist availability

**Sample Scoring Logic:**

```
final_score =
  (clinical_weight * urgency)
+ (time_weight * time_to_treatment)
+ (availability_weight * readiness)
```

#### Step 3: Recommendation Output

```
{
  "recommended_facility": "Hospital A",
  "specialty": "Interventional Cardiology",
  "eta": "12 minutes",
  "reason": "Fastest treatment for high-risk cardiac case",
  "alternatives": [
    {
      "facility": "Hospital B",
      "delay": "+6 minutes"
    }
  ]
}
```

---

### 5. Specialist Resolution Service

**Purpose:**

* Map case → care team → on-call doctor

**Inputs:**

* Hospital schedules
* On-call rosters
* Workload data

**Output:**

```
{
  "team": "Cardiology",
  "doctor_on_call": "Dr. X",
  "status": "available"
}
```

---

### 6. Dispatcher Interface

**Features:**

* Real-time alerts
* Priority levels
* Recommended routing
* Override capability

**Key UX Principles:**

* 5-second readability
* Clear reasoning
* Minimal cognitive load

---

### 7. Family Interface

**Purpose:**

* Provide transparency without overwhelming users

**Displays:**

* Recommended hospital
* Time-to-care
* Confirmation of specialist availability
* Simple explanation

**Example:**

> Recommended: Hospital A
> Reason: Fastest access to cardiac care
> Cardiologist available on arrival

---

### 8. Audit & Logging System

**Logs:**

* Inputs (vitals, ECG, symptoms)
* Risk scores
* Options considered
* Final recommendation
* Human overrides

**Purpose:**

* Compliance
* Debugging
* Clinical validation

---

## Data Flow

```
1. Edge device sends patient data
2. Ingestion API normalizes input
3. Risk service computes urgency
4. Dispatch engine filters + ranks options
5. Specialist service resolves care team
6. Recommendation sent to:
   - Dispatcher
   - Family interface
   - Hospital system
7. All actions logged for audit
```

---

## Guardrails

### Hard Constraints

* Never route critical cases to incapable facilities
* Always prioritize time-sensitive treatment
* No ranking based on subjective doctor ratings

### Soft Constraints

* Load balancing across hospitals
* Specialist workload optimization

---

## MVP Scope

Start with:

* Single use case (e.g., suspected cardiac emergency)
* Limited hospital network (2–3 facilities)
* Basic risk classification
* Simple time-to-treatment estimation
* On-call specialist mapping

Avoid in MVP:

* Complex trust scoring
* Full automation
* Multi-condition expansion

---

## Future Enhancements

* Predictive congestion modeling
* Personalized patient history integration
* Multi-condition triage expansion
* Continuous learning system (with validation)

---

## Tech Stack (Suggested)

**Backend:**

* Python (FastAPI)
* Node.js (real-time services)

**ML:**

* PyTorch / TensorFlow
* ONNX (edge deployment)

**Data:**

* PostgreSQL
* Redis (real-time caching)

**Integration:**

* FHIR APIs
* HL7 bridges

**Deployment:**

* Kubernetes
* Edge devices (NVIDIA Jetson / similar)

---

## Compliance Considerations

* Software as a Medical Device (SaMD)
* Clinical validation required
* Full audit trail mandatory
* Human oversight required at all stages

---

## Summary

This system is not about replacing clinicians or dispatchers.
It is about:

* Accelerating decisions
* Improving routing accuracy
* Increasing transparency
* Supporting better outcomes in time-critical cardiac care

---
