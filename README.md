# Cloud Resource Clustering

**Groups cloud workloads by how they use resources, and points out the odd ones.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square) ![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square)

## How it works

<p align="center"><img src="docs/diagrams/how-it-works.png" alt="How it works: CPU, memory and energy usage, Clean and scale, K-Means 3 groups, 2D cluster chart, Isolation Forest, Unusual workloads" width="784"></p>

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
