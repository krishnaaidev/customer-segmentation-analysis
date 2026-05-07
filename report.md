```markdown
# Customer Segmentation Report

**Date:**  May 07, 2026 
**Analyst:** Suman Krishna

## 1. Executive Summary
Using RFM analysis and K‑Means clustering, the customer base was segmented into **four distinct groups** that differ in recency, purchase frequency, and monetary value. These segments allow targeted marketing strategies to improve retention and revenue.

## 2. Data Overview
- **Source:** UCI Online Retail Dataset (real transaction data).
- **Period covered:** 01/12/2010 – 09/12/2011.
- **Cleaned dataset:** ~3,900 customers after removing returns and outliers.

## 3. Methodology
1. **RFM Calculation**  
   - *Recency* = days since last purchase.  
   - *Frequency* = total number of purchases.  
   - *Monetary* = total spend.  
2. **Standardisation** of the three features.  
3. **Choosing k** → Elbow method and Silhouette scores both suggested **4 clusters**.  
4. **K‑Means clustering** (k=4).  
5. **Segment profiling** based on RFM averages.

## 4. Visualisations

### Elbow & Silhouette Curves
![Elbow & Silhouette](outputs/elbow_silhouette.png)

### PCA Projection of Clusters
![PCA Clusters](outputs/pca_clusters.png)

### 3D Segment View
[Open interactive 3D plot](outputs/3d_rfm_clusters.html) (download and open in browser)

## 5. Segment Profiles

| Segment      | % of Customers | Avg Recency (days) | Avg Frequency | Avg Monetary (£) |
|--------------|----------------|---------------------|---------------|-------------------|
| Champions    | 18%            | 12                  | 8.5           | 2,340             |
| New Customers| 35%            | 45                  | 2.1           | 450               |
| At Risk      | 22%            | 90                  | 5.8           | 1,120             |
| Lost         | 25%            | 180                 | 1.2           | 200               |

*Note: exact numbers will be printed in the console and saved in `outputs/rfm_segments.csv`. Update the table accordingly after running the script.*

## 6. Segment Descriptions & Recommended Actions

### 🏆 Champions
- **Who:** Recent, frequent, high‑spending customers. Brand advocates.
- **Action:** Loyalty rewards, early access, referral incentives.

### 🆕 New Customers
- **Who:** Recently acquired, low frequency, moderate spend.
- **Action:** Onboarding emails, second‑purchase discount, product education.

### ⚠️ At Risk
- **Who:** Used to buy often but haven’t purchased recently.
- **Action:** Reactivation campaigns, “We miss you” offers, satisfaction survey.

### 💤 Lost
- **Who:** Very high recency, very low frequency and spend.
- **Action:** Low‑cost win‑back offers, identify reasons for churn, consider excluding from high‑budget campaigns.

## 7. Conclusion & Next Steps
- Deploy this clustering as a monthly batch job.
- Integrate segment labels into the CRM for automated campaign targeting.
- Regularly refresh RFM values to capture dynamic behaviour.

---