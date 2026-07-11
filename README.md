# Device Behavior Clustering

Unsupervised segmentation of Intune-managed devices into behavioral risk tiers using K-Means clustering, built to surface device health patterns before they escalate into compliance incidents.

## Business problem

Endpoint teams typically react to device issues one ticket at a time. This project asks a different question: can devices be grouped into meaningful behavioral segments — healthy, struggling, high risk — using only operational telemetry, with no manual labeling? If so, that segmentation can drive proactive lifecycle decisions (remediation, re-provisioning, retirement) instead of reactive ticket handling.

## Solution overview

A K-Means clustering pipeline trained on four device-level features. The optimal cluster count (k=3) was determined using the elbow method, then validated against known ground-truth labels in the synthetic dataset — the clustering recovered the true segments with 100% accuracy (200/200/200 devices, zero misclassification).

## Dataset

600 synthetic Intune-style devices across three roughly equal segments (healthy, struggling, high_risk). Features:

| Feature | Description |
|---|---|
| `enrollment_age_days` | Days since device enrollment |
| `compliance_failures_30d` | Compliance policy failures in the last 30 days |
| `app_install_success_rate` | Proportion of successful app installs |
| `assigned_policy_count` | Number of policies assigned to the device |

Data is fully synthetic — generated to resemble Intune managed-device telemetry patterns without using any real tenant, user, or device data. See `data/sample/devices.csv`.

## Approach

1. **EDA** (`notebooks/01_eda.ipynb`) — distribution analysis and correlation review across all four features.
2. **Preprocessing** — features scaled with `StandardScaler` prior to clustering, since K-Means relies on Euclidean distance and unscaled features with larger numeric ranges would dominate the distance calculation regardless of actual importance.
3. **Cluster selection** — elbow method across k=1 to k=10 identified k=3 as optimal.
4. **Clustering** — K-Means fit on scaled features, cluster labels assigned.
5. **Visualization** — PCA reduced the 4D feature space to 2D for plotting (92.4% of variance retained in 2 components), confirming visually distinct, well-separated clusters.

## Results

| Cluster | Label | Enrollment Age | Failures/30d | Install Success | Policies | Profile |
|---|---|---|---|---|---|---|
| 1 | Healthy | ~106 days | 0.46 | 94% | 6.4 | Newly enrolled, low policy burden, minimal issues |
| 2 | Struggling | ~363 days | 3.6 | 76% | 11.3 | Mid-lifecycle devices showing early drift |
| 0 | High Risk | ~895 days | 12.1 | 47% | 18.2 | Long-enrolled, policy-heavy, high failure rate |

**Operational takeaway:** device risk correlates strongly with enrollment age and policy accumulation. Older devices carry heavier policy loads and show declining app install reliability — a pattern that supports proactive lifecycle review rather than reactive ticket handling.

K-Means clustering achieved perfect recovery of ground-truth segments (200/200/200, no misclassification), validating that the four selected features carry strong, genuinely separable signal.

![PCA cluster scatter](docs/pca_cluster_scatter.png)

## Project structure

```
device-behavior-clustering/
├── data/sample/          synthetic device dataset
├── notebooks/
│   ├── 01_eda.ipynb       exploratory data analysis
│   └── 02_kmeans_clustering.ipynb   scaling, elbow method, K-Means, PCA
├── docs/                  saved plots (distributions, correlation, elbow, PCA scatter)
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone https://github.com/richmayur/device-behavior-clustering.git
cd device-behavior-clustering
pip install -r requirements.txt
```

## Usage

Open either notebook in Jupyter or VS Code and run cells top to bottom:

```bash
jupyter notebook notebooks/01_eda.ipynb
jupyter notebook notebooks/02_kmeans_clustering.ipynb
```

## Roadmap

- Add anomaly detection layer (Isolation Forest) to flag devices that don't fit any cluster cleanly
- Extend to a live scoring script that assigns new devices to clusters without retraining
- Integrate with `azureml-compliance-risk-mlops` for production deployment

## Limitations

- Trained on synthetic data with deliberately separable segments; real-world device telemetry will likely show more overlap between clusters
- Static clustering — does not currently support incremental updates as new devices enroll
- No anomaly/outlier detection layer yet; K-Means assigns every device to a cluster even if it doesn't fit well

## Certification mapping

Supports AI-300 experimentation, model comparison, and evaluation habits ahead of Azure ML MLOps work (`azureml-compliance-risk-mlops`).

## License

MIT
