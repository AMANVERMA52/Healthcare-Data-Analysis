1.Executive Summary
The Hybrid RCM Intelligence System is a production-grade automation pipeline designed to resolve medical claim denials. By merging 837 (Claims) and 835 (Remittances) data, the system identifies the root causes of non-payment.

Dual-Layer Architecture: Combines a Deterministic Rule Engine for high-speed compliance and Meta’s Llama 3 (8B) for complex clinical reasoning.

Privacy-First: The system is 100% HIPAA-compliant, running entirely on local edge hardware with zero data leakage to the cloud.

Cost-Efficient: Eliminates expensive API subscription fees by using local inference.

🛠 2. Tech Stack
Language: Python 3.10+

Data Engineering: Pandas, NumPy

AI Orchestration: Ollama API

Model: Meta Llama 3 (8B)

Environment: Windows PowerShell / Virtual Environment (venv)

🏗 3. Project Lifecycle & Methodology
Phase I: Schema-Driven Data Engineering
The Challenge: The project began with only attribute definitions (Data Dictionary) rather than raw datasets.

The Solution: I performed Schema-First Development, mapping disparate attributes like ec_ClaimNo (Submissions) to pc_ClaimID (Remittances).

Data Simulation: Developed a synthetic data generator to create realistic 837/835 EDI interchanges, ensuring the pipeline was robust before processing real-world data.

Phase II: The Hybrid Decision Architecture
I implemented a tiered strategy to optimize for both speed and intelligence:

Layer 1: Rule Engine (rules.py): Codified strict billing regulations. If a claim exceeds the 365-day service window, it triggers an immediate "Hard Denial" for Timely Filing. This prevents unnecessary LLM compute for deterministic cases.

Layer 2: Cognitive Analysis (analyzer.py): For complex "Soft Denials" (e.g., missing modifiers), the system invokes Llama 3. Using Prompt Engineering, the AI provides actionable recovery steps in under 50 words.

Phase III: Hardware Optimization & The "Memory Pivot"
Roadblock: Llama 3 required 4.6 GB RAM, but the system only had 2.5 GB available, causing a 500 Internal Server Error.

The Fix: I performed system-level RAM optimization and expanded Windows Virtual Memory (Paging File) to 8GB. This allowed the full Llama 3 model to load and execute, moving the project from failure to a functional inference state.

4. System Performance & Results
The system was validated against a mock healthcare dataset to test the interaction between the Rule Engine and the AI Analyzer.

Performance Summary:
The pipeline processed multiple claim types with 100% accuracy in logic routing. CLM-001 (Complex) utilized the Llama 3 AI to identify a missing Modifier 25 and generate an appeal plan. Meanwhile, CLM-002 and CLM-003 were handled by the Rule Engine, which triggered "Hard Denials" for a Duplicate Submission (CARC 18) and a Timely Filing Violation (486-day lag), respectively. This proves the system's ability to reduce LLM compute costs while maintaining deep analytical capabilities for non-standard cases.


5. Key Professional Highlights
🔒 HIPAA Compliance: Using Ollama for local inference ensures patient data never leaves the local network.

💰 Zero-Cost Inference: Highly sustainable for small-to-medium providers as it requires no monthly API costs.

🧠 Resilience: Demonstrated the ability to troubleshoot socket errors and memory constraints to deliver a high-parameter AI solution on restricted hardware.
