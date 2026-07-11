def svm_compounding_game():
    # 1. Scenario: Sterile Compounding Quality Assurance
    print("--- 🛡️ THE COMPOUNDING CLARIFIER: SVM QUALITY SHIELD 🛡️ ---")
    print("Mission: Establish a geometric boundary to isolate contaminated IV batches.")
    print("Goal: Evaluate a Support Vector Machine hyperplane to shield patients from harm.")

    # 2. Historical Reference Vector Matrix (Continuous Features to Binary Targets)
    # Features: [Refractive Index Deviation, Particulate Scattering Coefficient]
    # Target Target Mapping: 1 = Sterile/Approved, -1 = Contaminated/Rejected
    lab_records = [
        {"features": [1.2, 0.8], "label":  1, "desc": "Passed Sterility Verification"},
        {"features": [0.9, 1.1], "label":  1, "desc": "Passed Sterility Verification"},
        {"features": [2.8, 3.2], "label": -1, "desc": "Rejected - Particulate Detected"},
        {"features": [3.1, 2.7], "label": -1, "desc": "Rejected - Concentration Spike"},
    ]

    print("\n--- 🖥️ HISTORICAL LABORATORY QA BATCH RECORDS ---")
    for idx, record in enumerate(lab_records):
        status = "APPROVED (1)" if record["label"] == 1 else "REJECTED (-1)"
        print(f"Batch {idx+1}: Refractive Dev = {record['features'][0]} | Particulate Scale = {record['features'][1]} -> Status: {status}")

    # 3. Model Parameters: Pre-calculated Hyperplane Vector Weights and Bias
    # In a full training cycle, these are optimized using sequential minimal optimization (SMO).
    # The linear formula for the decision plane is: f(x) = (w1 * x1) + (w2 * x2) + b
    w1 = -0.8
    w2 = -0.6
    b  =  2.5

    print("\n--- 📊 ESTABLISHED HYPERPLANE EQUATION ---")
    print(f"Decision Boundary Line: ({w1:.1f} * Refractive) + ({w2:.1f} * Particulate) + {b:.1f} = 0")

    # 4. Incoming High-Alert Compounding Query Batch
    # A fresh batch comes out of the cleanroom clean hood and enters the scanning dock.
    test_batch_x = [1.1, 0.9]
    print(f"\n--- 🚨 QUALITY INSPECTION: SCANNING FRESH INTRAVENOUS BATCH ---")
    print(f"Intake Scanner Telemetry -> Refractive Dev: {test_batch_x[0]} | Particulate Scale: {test_batch_x[1]}")

    # 5. The Math: Computing the Dot Product / Decision Value (z)
    # Equation: z = w·x + b
    z = (w1 * test_batch_x[0]) + (w2 * test_batch_x[1]) + b
    print(f"\n--- 🔄 GEOMETRIC HYPERPLANE PROJECTION ---")
    print(f"Computed Distance Metric Relative to Safety Margin (z): {z:.4f}")

    # 6. Hard Margin Sign Threshold Decision Rule
    # If f(x) >= 0, predict class 1. If f(x) < 0, predict class -1.
    if z >= 0.0:
        prediction = 1
        verdict = "✅ STERILITY SHIELD CLEAR: BATCH PASSED AND APPROVED FOR DISPENSING"
    else:
        prediction = -1
        verdict = "❌ SAFETY TRIPWIRE FLAGGED: CONTAMINATED BATCH REJECTED AND LOCKED IN BIOHAZARD BIN"

    print(f"\nAutomated Laboratory Classification Decision: {verdict}")

    # 7. Ground Truth Quality Audit Verification
    actual_truth = 1 
    if prediction == actual_truth:
        print("\n🏆 SUCCESS: Your SVM engine drew an uncompromised margin of absolute clinical safety!")
        print("The IV bag is routed to the ICU unit to protect patient health.")
    else:
        print("\n💥 SYSTEM FAILURE: Geometric overlap error! A toxic mixture escaped containment.")

if __name__ == "__main__":
    svm_compounding_game()
