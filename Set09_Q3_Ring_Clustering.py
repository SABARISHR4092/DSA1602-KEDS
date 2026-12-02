"""Set 9 - Q3: Linkage merge heights and concentric-circle clustering.
Install: pip install numpy matplotlib scikit-learn scipy
"""
import numpy as np, matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage
from sklearn.datasets import make_circles
from sklearn.cluster import KMeans,AgglomerativeClustering,DBSCAN
from sklearn.metrics import adjusted_rand_score
points=np.array([[2],[3],[7],[10],[18]])
for method in ["single","complete","average"]:
    Z=linkage(points,method=method)
    print(method,"merge heights:",np.round(Z[:,2],3))
X,y=make_circles(n_samples=700,factor=.45,noise=.05,random_state=42)
models={"KMeans":KMeans(n_clusters=2,random_state=42,n_init=10),
        "Agglomerative complete":AgglomerativeClustering(n_clusters=2,linkage="complete"),
        "Agglomerative single":AgglomerativeClustering(n_clusters=2,linkage="single"),
        "DBSCAN":DBSCAN(eps=.15,min_samples=5)}
fig,axes=plt.subplots(2,2,figsize=(10,8))
for ax,(name,model) in zip(axes.ravel(),models.items()):
    labels=model.fit_predict(X);ax.scatter(X[:,0],X[:,1],c=labels,s=8);ax.set_title(f"{name} (ARI={adjusted_rand_score(y,labels):.2f})")
plt.tight_layout();plt.show()
for eps in [.10,.15,.20,.25,.30]:
    labels=DBSCAN(eps=eps,min_samples=5).fit_predict(X)
    print("DBSCAN eps",eps,"clusters",len(set(labels)-{-1}),"noise",sum(labels==-1))
