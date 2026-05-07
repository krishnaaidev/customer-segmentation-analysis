"""
Customer Segmentation using RFM and K-Means.
Usage: python src/customer_segmentation.py
Outputs are saved to ../outputs/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
import os
import urllib.request
import time

# Ensure output directory exists
os.makedirs("../outputs", exist_ok=True)

# ------------------------------
# 1. LOAD DATA (with retry + fallback URL)
# ------------------------------
print("Loading data...")

def load_data():
    # Attempt using ucimlrepo with retries
    for attempt in range(3):
        try:
            from ucimlrepo import fetch_ucirepo
            online_retail = fetch_ucirepo(id=352)
            df = online_retail.data.original
            return df
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(2)

    # Fallback: download Excel from UCI archive
    print("Falling back to direct download...")
    url = "https://archive.ics.uci.edu/static/public/352/online+retail.xlsx"
    local_file = "online_retail.xlsx"
    urllib.request.urlretrieve(url, local_file)
    df = pd.read_excel(local_file, engine='openpyxl')
    print("Downloaded and loaded via Excel file.")
    return df

df = load_data()

# UCI columns: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country
df = df[['CustomerID', 'InvoiceDate', 'Quantity', 'UnitPrice']].dropna(subset=['CustomerID'])
df['CustomerID'] = df['CustomerID'].astype(int)
df['Total'] = df['Quantity'] * df['UnitPrice']
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# ------------------------------
# 2. RFM CALCULATION
# ------------------------------
snapshot_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)

rfm = df.groupby('CustomerID').agg(
    Recency=('InvoiceDate', lambda x: (snapshot_date - x.max()).days),
    Frequency=('InvoiceDate', 'count'),
    Monetary=('Total', 'sum')
)

# Remove extreme outliers
rfm = rfm[(rfm['Monetary'] < rfm['Monetary'].quantile(0.99)) &
          (rfm['Frequency'] < rfm['Frequency'].quantile(0.99))]

# ------------------------------
# 3. SCALE DATA
# ------------------------------
scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm)
rfm_scaled = pd.DataFrame(rfm_scaled, index=rfm.index, columns=rfm.columns)

# ------------------------------
# 4. FIND OPTIMAL K
# ------------------------------
wcss = []
silhouette_scores = []
K_range = range(2, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(rfm_scaled)
    wcss.append(kmeans.inertia_)
    silhouette_scores.append(silhouette_score(rfm_scaled, kmeans.labels_))

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
ax[0].plot(K_range, wcss, 'bo-')
ax[0].set_title('Elbow Method')
ax[1].plot(K_range, silhouette_scores, 'ro-')
ax[1].set_title('Silhouette Score')
plt.tight_layout()
plt.savefig("/Users/sumankrishna/Desktop/Suman Krishna/EduTech Solutions/customer-segmentation-analysi/outputs/elbow_silhouette.png", dpi=150)
plt.close()
print("Elbow & silhouette plot saved.")

# ------------------------------
# 5. K-MEANS CLUSTERING (k=4)
# ------------------------------
optimal_k = 4
kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)

# ------------------------------
# 6. SEGMENT PROFILES
# ------------------------------
cluster_profile = rfm.groupby('Cluster').agg(
    Recency=('Recency', 'mean'),
    Frequency=('Frequency', 'mean'),
    Monetary=('Monetary', 'mean'),
    Count=('Cluster', 'count')
)
cluster_profile['Percentage'] = (cluster_profile['Count'] / cluster_profile['Count'].sum() * 100).round(1)

def name_segment(row):
    med_rec = rfm['Recency'].median()
    med_freq = rfm['Frequency'].median()
    if row['Recency'] < med_rec and row['Frequency'] > med_freq:
        return 'Champions'
    elif row['Recency'] < med_rec and row['Frequency'] < med_freq:
        return 'New Customers'
    elif row['Recency'] > med_rec and row['Frequency'] > med_freq:
        return 'At Risk'
    else:
        return 'Lost'

cluster_profile['Segment'] = cluster_profile.apply(name_segment, axis=1)
print("\nSegment profiles:")
print(cluster_profile[['Segment', 'Count', 'Percentage']])

# ------------------------------
# 7. VISUALISATIONS
# ------------------------------
# PCA 2D plot
pca = PCA(n_components=2)
pca_data = pca.fit_transform(rfm_scaled)
rfm['PC1'] = pca_data[:, 0]
rfm['PC2'] = pca_data[:, 1]

plt.figure(figsize=(8, 6))
sns.scatterplot(data=rfm, x='PC1', y='PC2', hue='Cluster', palette='Set2', s=50)
plt.title('Customer Segments (PCA Projection)')
plt.savefig("/Users/sumankrishna/Desktop/Suman Krishna/EduTech Solutions/customer-segmentation-analysi/outputs/pca_clusters.png", dpi=150)
plt.close()

# 3D interactive plot
fig = px.scatter_3d(
    rfm, x='Recency', y='Frequency', z='Monetary',
    color=rfm['Cluster'].astype(str),
    title='3D RFM Segments',
    labels={'color': 'Cluster'},
    opacity=0.7
)
fig.write_html("/Users/sumankrishna/Desktop/Suman Krishna/EduTech Solutions/customer-segmentation-analysi/outputs/3d_rfm_clusters.html")
print("3D plot saved as HTML.")

# ------------------------------
# 8. SAVE SEGMENTS CSV
# ------------------------------
rfm.to_csv("/Users/sumankrishna/Desktop/Suman Krishna/EduTech Solutions/customer-segmentation-analysi/outputs/rfm_segments.csv", index=True)
print("All outputs saved to '/Users/sumankrishna/Desktop/Suman Krishna/EduTech Solutions/customer-segmentation-analysi/outputs/'")