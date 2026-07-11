# 🛡️ The Compounding Clarifier: SVM Quality Shield

An interactive Supervised Learning simulation designed to teach **Support Vector Machines (SVM)**, **Maximum-Margin Hyperplanes**, and **Sign-Based Decision Boundaries** from scratch. You play as a Lead Sterile Compounding Quality Assurance Pharmacist constructing an automated validation shield that projects continuous optical scan telemetry (Refractive Index and Particulate Scattering) into a geometric coordinate grid to cleanly isolate safe, sterile IV batches from toxic, contaminated mixtures.

## 🎓 Learning Objectives

This project focuses on teaching:
* **Support Vector Machine Frameworks:** Building linear spatial partitions that maximize the physical geometric clearance distance between competing data clusters.
* **The Maximum-Margin Hyperplane:** Understanding how decision boundaries are optimized for maximum structural tolerance rather than just simple split criteria.
* **Support Vector Anchors:** Recognizing the critical frontline data samples that explicitly pin and dictate the tilt and positioning of the spatial hyperplane boundary.
* **Sign-Based Hard Decision Logic:** Applying categorical sign threshold rules ($sgn(w \cdot x + b)$) to output deterministic execution states ($1$ or $-1$) instantly.

---

## ✨ Features

* **Clinical Quality Assurance Scenario:** Contextualizes multi-variable geometric boundary lines within a strict cleanroom workflow, sterile safety net, and hospital risk framework.
* **Dot Product Hyperplane Projections:** Computes multi-feature spatial coordinate dot products transparently, showing real-time positioning metrics relative to the margin center.
* **Hard Threshold Separation:** Bypasses decimal probabilities to demonstrate structural vector classification using positive/negative mathematical bounds.
* **Zero External Dependencies:** Programmed using nothing but core Python operations and primitive lists—no matrix mathematical frameworks or complex libraries required.

---

## 🚀 How to Run the Game

### 1. Prerequisites
You only need **Python 3** installed.

### 2. Setup and Execution
1.  **Clone the Repo:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/compounding-clarifier-svm.git](https://github.com/YOUR_USERNAME/compounding-clarifier-svm.git)
    cd compounding-clarifier-svm
    ```
2.  **Save the Code:** Save the provided script as `compounding_svm.py`.
3.  **Run the Script:**
    ```bash
    python compounding_svm.py
    ```

### 3. Gameplay Instructions
1.  **Audit Historical QA Logs:** Analyze past sterile validation batches mapped as multi-feature continuous metrics with static target labels ($1 = \text{Sterile}$, $-1 = \text{Contaminated}$).
2.  **Examine the Hyperplane Bounds:** Review the operational weights ($\vec{w}$) and bias ($b$) equations that form the structural safety wall across the data field.
3.  **Process a Fresh Scanner Telemetry:** Watch the system process an active cleanroom scan yielding a borderline telemetry profile ($1.1$ Refractive Dev, $0.9$ Particulate Scale).
4.  **Evaluate the Triage Decision:** Track the geometric vector projection as the engine confirms whether the bag passes safely to the ICU or trips the biohazard containment lock.

---

## 🧠 Code Structure Highlights

### Hyperplane Coordinate Dot Product
The geometric engine processes the input vector against optimization weights and baseline intercepts to calculate the exact spatial displacement score.

```python
# Linear SVM Hyperplane Projection: z = (w1 * x1) + (w2 * x2) + b
z = (w1 * test_batch_x[0]) + (w2 * test_batch_x[1]) + b

