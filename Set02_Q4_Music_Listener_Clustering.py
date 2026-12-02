"""Set 2 - Q4: Music listener clustering using K-Means and Agglomerative.
Install: pip install numpy pandas matplotlib scikit-learn scipy
Synthetic 8,000-listener data is generated because no dataset is supplied.
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, davies_bouldin_score
from scipy.cluster.hierarchy import linkage, dendrogram
rng = np.random.default_rng(42)
X = np.column_stack([rng.gamma(2, 3, 8000), rng.integers(1, 12, 8000),
                     rng.beta(2, 5, 8000), rng.poisson(3, 8000), rng.beta(2, 2, 8000)])
X = StandardScaler().fit_transform(X)
inertias, silhouettes = [], []
for k in range(2, 9):
    km = KMeans(n_clusters=k, random_state=42, n_init=10).fit(X)
    inertias.append(km.inertia_); silhouettes.append(silhouette_score(X, km.labels_, sample_size=2000))
best_k = range(2, 9)[int(np.argmax(silhouettes))]
print("Silhouette scores:", dict(zip(range(2,9), silhouettes)), "Chosen k:", best_k)
km = KMeans(n_clusters=best_k, random_state=42, n_init=10).fit(X)
# Agglomerative is computationally heavy; use a representative sample for comparison.
sample = X[:1200]
agg = AgglomerativeClustering(n_clusters=best_k, linkage="ward").fit(sample)
print("KMeans silhouette:", silhouette_score(X, km.labels_, sample_size=2000))
print("KMeans Davies-Bouldin:", davies_bouldin_score(X, km.labels_))
print("Agglomerative silhouette (sample):", silhouette_score(sample, agg.labels_))
print("Agglomerative Davies-Bouldin (sample):", davies_bouldin_score(sample, agg.labels_))
plt.figure(); plt.plot(range(2,9), inertias, marker="o"); plt.xlabel("k"); plt.ylabel("Inertia"); plt.title("Elbow Method")
plt.figure(); plt.plot(range(2,9), silhouettes, marker="o"); plt.xlabel("k"); plt.ylabel("Silhouette"); plt.title("Silhouette Scores")
plt.figure(figsize=(10,4)); dendrogram(linkage(sample[:100], method="ward")); plt.title("Agglomerative Dendrogram (100 listeners)")
plt.show()
