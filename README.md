# Customer Segmentation Analysis

Perform **RFM analysis** and **K‑Means clustering** on real retail transaction data to identify distinct customer segments. The project outputs actionable segment profiles, visualizations, and a final marketing‑ready report.

## Project Structure
customer-segmentation-analysis/
├── src/
│ └── customer_segmentation.py # Main analysis script
├── outputs/ # Generated automatically
│ ├── elbow_silhouette.png
│ ├── pca_clusters.png
│ ├── 3d_rfm_clusters.html
│ └── rfm_segments.csv
├── report.md # Final segmentation report
├── requirements.txt
└── README.md


## Methodology
1. **RFM Calculation** – Recency, Frequency, Monetary value per customer.
2. **Standardisation** – Scale features for clustering.
3. **Optimal k Selection** – Elbow method & Silhouette score.
4. **K‑Means Clustering** – Assign each customer to a segment.
5. **Segment Profiling** – Label clusters as Champions, New Customers, At Risk, Lost.
6. **Visualisation** – PCA plot, interactive 3D scatter, metrics summary.

## How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/customer-segmentation-analysis.git
cd customer-segmentation-analysis
pip install -r requirements.txt
python src/customer_segmentation.py

All outputs (plots, CSV, HTML) will appear inside the outputs/ directory.

5. View the Report

Open report.md for the full analysis with embedded visuals.

Customisation

Dataset – Replace the data loading part with your own CSV/Excel file. Ensure columns CustomerID, InvoiceDate, Quantity, UnitPrice exist.
Number of clusters – Change optimal_k after inspecting the elbow plot.
Segment naming – Adjust the name_segment function logic to match your business rules.
Dependencies

pandas, numpy
matplotlib, seaborn, plotly
scikit-learn
ucimlrepo, openpyxl (for fallback data download)
