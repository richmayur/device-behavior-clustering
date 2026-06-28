"""
generate_devices.py
Generates synthetic Intune-style device telemetry for clustering.
Three natural populations: healthy, struggling, high-risk.
"""

import numpy as np
import pandas as pd

RNG = np.random.default_rng(seed=42)
N_PER_SEGMENT = 200  # 600 devices total


def make_healthy(n):
    """Recently enrolled, rarely fails, high app success, moderate policies."""
    return pd.DataFrame({
        "enrollment_age_days":        RNG.integers(30, 180, n),
        "compliance_failures_30d":    RNG.integers(0, 2, n),
        "app_install_success_rate":   RNG.uniform(0.88, 1.0, n).round(3),
        "assigned_policy_count":      RNG.integers(4, 10, n),
        "segment_label":              "healthy",
    })


def make_struggling(n):
    """Mid-age devices, occasional failures, lower app success, more policies."""
    return pd.DataFrame({
        "enrollment_age_days":        RNG.integers(180, 540, n),
        "compliance_failures_30d":    RNG.integers(2, 6, n),
        "app_install_success_rate":   RNG.uniform(0.65, 0.88, n).round(3),
        "assigned_policy_count":      RNG.integers(8, 16, n),
        "segment_label":              "struggling",
    })


def make_high_risk(n):
    """Old devices, frequent failures, poor app success, policy-heavy."""
    return pd.DataFrame({
        "enrollment_age_days":        RNG.integers(540, 1200, n),
        "compliance_failures_30d":    RNG.integers(6, 20, n),
        "app_install_success_rate":   RNG.uniform(0.30, 0.65, n).round(3),
        "assigned_policy_count":      RNG.integers(12, 25, n),
        "segment_label":              "high_risk",
    })


def main():
    df = pd.concat([
        make_healthy(N_PER_SEGMENT),
        make_struggling(N_PER_SEGMENT),
        make_high_risk(N_PER_SEGMENT),
    ], ignore_index=True)

    # Shuffle so segments aren't in order
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    # Add a device ID column
    df.insert(0, "device_id", [f"DEV-{str(i).zfill(4)}" for i in range(1, len(df) + 1)])

    out_path = "data/sample/devices.csv"
    df.to_csv(out_path, index=False)
    print(f"Saved {len(df)} devices to {out_path}")
    print(df["segment_label"].value_counts())
    print(df.head())


if __name__ == "__main__":
    main()