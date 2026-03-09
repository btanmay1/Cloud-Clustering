# Cloud Resource Usage Analysis using K-Means Clustering
# Author: Tanmay Bansal

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest

import warnings
warnings.filterwarnings("ignore")

# Load dataset
df = pd.read_csv("data/cloud_resource_allocation_dataset.csv")

print("Dataset Shape:", df.shape)

# ---------------- Data Cleaning ----------------
for col in df.select_dtypes(include=['float64','int64']).columns:
    df[col].fillna(df[col].mean(), inplace=True)

for col in df.select_dtypes(include='object').columns:
    df[col].fillna(df[col].mode()[0], inplace=True)

df.drop_duplicates(inplace=True)

# Encode categorical data
if "Workload_Type" in df.columns:
    df = pd.get_dummies(df, columns=["Workload_Type"], drop_first=True)

# ---------------- Feature Scaling ----------------
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

# ---------------- Elbow Method ----------------
inertia = []
for k in range(1,7):
    model = KMeans(n_clusters=k, random_state=42, n_init=20)
    model.fit(scaled_data)
    inertia.append(model.inertia_)

# ---------------- KMeans Clustering ----------------
kmeans = KMeans(n_clusters=3, random_state=42, n_init=20)
labels = kmeans.fit_predict(scaled_data)
df["Cluster"] = labels

# ---------------- Silhouette Score ----------------
score = silhouette_score(scaled_data, labels)
print("Silhouette Score:", round(score,4))

# ---------------- PCA Visualization ----------------
pca = PCA(n_components=2)
pca_data = pca.fit_transform(scaled_data)

plt.scatter(pca_data[:,0], pca_data[:,1], c=labels, cmap="viridis")
plt.title("Cluster Visualization (PCA)")
plt.show()

# ---------------- Anomaly Detection ----------------
features = ["CPU_Usage (%)","Memory_Usage (MB)","Energy_Consumption (Watts)"]
iso = IsolationForest(contamination=0.05, random_state=42)

df["Anomaly"] = iso.fit_predict(df[features])
df["Anomaly_Flag"] = df["Anomaly"] == -1

print("Anomalies Detected:", df["Anomaly_Flag"].sum())
