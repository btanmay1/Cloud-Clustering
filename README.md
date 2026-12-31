# Cloud Resource Clustering

**Groups cloud workloads by how they use resources, and points out the odd ones.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square) ![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square)

## How it works

```mermaid
flowchart LR
    D[CPU, memory and<br/>energy usage] --> C[Clean and scale]
    C --> K[K-Means<br/>3 groups]
    K --> P[2D cluster chart]
    C --> I[Isolation Forest]
    I --> A([Unusual<br/>workloads])
```

| Question | Method |
|---|---|
| Which workloads behave alike? | K-Means |
| Are the groups clear? | Silhouette score |
| Which ones look wrong? | Isolation Forest (top 5%) |

## Run it

> 📁 **Bring your own data.** The CSV in this repo is only a placeholder. Save yours as `data/cloud_resource_allocation_dataset.csv` with the columns `CPU_Usage (%)`, `Memory_Usage (MB)`, `Energy_Consumption (Watts)` and, optionally, `Workload_Type`.

```bash
pip install -r requirements.txt
python cloud_clustering.py
```
