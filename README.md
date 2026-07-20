# Hybrid Neuro-Symbolic Healthcare Claims Intelligence System

A production-oriented AI system that automates healthcare claim denial analysis by combining **deterministic billing rules** with **local Large Language Model (LLM) reasoning**.

The system processes healthcare claim workflows by integrating **837 claim transactions** and **835 remittance records**, identifying denial root causes, and generating actionable recovery recommendations using a hybrid decision architecture.

---

# Overview

Healthcare claim denials require both:

- **Rule-based validation** for deterministic billing issues
- **Contextual reasoning** for complex documentation and coding problems

Using only rules makes the system rigid, while using only LLMs introduces unnecessary cost, latency, and potential hallucination risks.

This project implements a **hybrid neuro-symbolic architecture**:

```
                  Healthcare Claim Data
                          |
                          v
                 EDI Processing Pipeline
                          |
                          v
              +--------------------------+
              |     Decision Router      |
              +--------------------------+
                    /              \
                   /                \
                  v                  v

        Rule-Based Engine        Llama 3 (8B)
        (Symbolic Layer)         (Neural Layer)

        Deterministic            Complex reasoning
        billing rules             & recommendations

                   \                /
                    \              /
                     v            v

              Denial Analysis Report
```

---

# System Architecture

## 1. Data Engineering Layer

The system follows a **schema-first development approach**.

Instead of relying on raw healthcare datasets, the pipeline begins from healthcare data definitions and builds structured processing logic.

## Supported Data Sources

### 837 - Healthcare Claim Submission

Contains:

- Patient and provider claim information
- Service details
- Procedure codes
- Claim dates
- Billing information


### 835 - Healthcare Remittance Advice

Contains:

- Payment information
- Adjustment reasons
- Denial codes
- Payer responses


The pipeline performs:

- Schema-driven ingestion
- Claim ID mapping
- Claim-remittance reconciliation
- Synthetic EDI transaction generation

---

# Hybrid AI Decision Architecture

## Layer 1: Rule-Based Billing Engine

The symbolic layer handles deterministic denial scenarios.

Examples:

### Timely Filing Violation

```
IF submission_date - service_date > allowed_window:

    Denial = "Timely Filing Violation"
```

### Duplicate Claim Detection

```
IF claim_id exists previously:

    Denial = "Duplicate Submission"
```

Advantages:

- Fast execution
- Explainable decisions
- No model inference cost
- No hallucination risk

---

## Layer 2: Llama 3 Reasoning Engine

Complex cases are routed to the LLM for contextual analysis.

Example:

Input:

```
Claim denied due to insufficient documentation.
Analyze possible causes and recommend recovery steps.
```

Output:

```
Possible Cause:
Missing modifier documentation.

Recommended Action:
Review clinical notes and submit corrected claim.
```

The LLM handles:

- Ambiguous denial reasons
- Documentation analysis
- Appeal recommendation generation
- Natural language explanations

---

# Processing Workflow

```
837 Claim + 835 Remittance
            |
            v
    Data Validation Layer
            |
            v
    Claim-Reconciliation Engine
            |
            v
    Denial Classification
            |
     --------------------
     |                  |
     v                  v

 Rule Engine        Llama 3

     |                  |
     --------------------
            |
            v

  Final Denial Report
```

---

# Tech Stack

## Programming

- Python 3.10+

## Data Processing

- Pandas
- NumPy

## AI / LLM

- Meta Llama 3 (8B)
- Ollama
- Prompt Engineering

## Development Environment

- Python Virtual Environment
- Windows PowerShell

---

# Privacy-Focused Local Inference

Healthcare workflows involve sensitive information, making data privacy an important consideration.

Instead of sending claim information to external APIs, the system performs inference locally:

```
Healthcare Data
      |
      v
Local Ollama Runtime
      |
      v
Llama 3 Inference
```

Advantages:

- No external API dependency
- Reduced data exposure
- Lower inference cost
- Offline processing capability

---

# Hardware Optimization

Running an 8B parameter model on limited hardware introduced memory constraints.

## Challenge

Initial inference failed because available system memory was insufficient for model execution.

## Solution

Implemented:

- System memory optimization
- Virtual memory expansion
- Local inference configuration tuning

Result:

Successfully deployed Llama 3 inference on constrained hardware.

---

# Validation Results

The system was tested using synthetic healthcare claim scenarios.

## Test Cases

| Claim Type | Processing Method | Result |
|---|---|---|
| Missing Modifier | Llama 3 Reasoning | Generated recovery recommendation |
| Duplicate Submission | Rule Engine | Identified denial reason |
| Timely Filing Violation | Rule Engine | Detected filing issue |

## Observations

- Deterministic claims were resolved without LLM usage
- Complex claims were routed for AI reasoning
- Hybrid architecture reduced unnecessary model inference

---

# Project Structure

```
Healthcare-Claims-Intelligence/
│
├── data/
│   ├── synthetic_claims/
│   └── remittance_data/
│
├── rules.py
│   Rule engine implementation
│
├── analyzer.py
│   Llama 3 reasoning module
│
├── generator.py
│   Synthetic EDI generation
│
├── pipeline.py
│   End-to-end workflow
│
├── requirements.txt
└── README.md
```

---

# Future Improvements

Potential extensions:

- Retrieval-Augmented Generation (RAG) with payer policies
- Automated ICD/CPT code validation
- Confidence scoring for LLM outputs
- Human-in-the-loop approval workflow
- Integration with real healthcare EDI systems
- Evaluation benchmark using larger claim datasets

---

# Key Engineering Contributions

This project demonstrates:

- Hybrid AI architecture design
- Neuro-symbolic reasoning systems
- Local LLM deployment
- Healthcare workflow automation
- Data pipeline engineering
- Resource-constrained model deployment

---

# Author

**Aman Verma**

B.Tech Computer Science Engineering  
IIIT Bhopal
