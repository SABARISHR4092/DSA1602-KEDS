"""Set 8 - Q3: K-means by hand and from scratch, elbow and silhouette.
Install: pip install numpy matplotlib scikit-learn
"""
import numpy as np, matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score
points=np.array([1,2,3,9,10,11,18,24,28],dtype=float)
centroids=np.array([1.,28.])
print("Manual K-means:")
for iteration in range(10):
    labels=np.argmin(abs(points[:,None]-centroids[None,:]),axis=1)
    new=np.array([points[labels==k].mean() if np.any(labels==k) else centroids[k] for k in range(2)])
    print("Iteration",iteration+1,"clusters:",[points[labels==k].tolist() for k in range(2)],"centroids:",new)
    if np.allclose(new,centroids):break
    centroids=new
X,_=make_blobs(n_samples=500,centers=4,cluster_std=1.2,random_state=42)
def kmeans(X,k,max_iter=100):
    rng=np.random.default_rng(42); C=X[rng.choice(len(X),k,replace=False)].copy()
    for _ in range(max_iter):
        lab=np.argmin(((X[:,None,:]-C[None,:,:])**2).sum(axis=2),axis=1)
        new=np.array([X[lab==i].mean(axis=0) if np.any(lab==i) else C[i] for i in range(k)])
        if np.allclose(C,new):break
        C=new
    return lab,C
inertia=[];sil=[]
for k in range(2,8):
    lab,C=kmeans(X,k); inertia.append(((X-C[lab])**2).sum());sil.append(silhouette_score(X,lab))
print("Silhouette:",dict(zip(range(2,8),np.round(sil,3))))
plt.figure();plt.plot(range(2,8),inertia,marker="o");plt.title("Elbow Method");plt.xlabel("k");plt.ylabel("WCSS")
plt.figure();plt.plot(range(2,8),sil,marker="o");plt.title("Silhouette Scores");plt.xlabel("k");plt.ylabel("Score")
plt.show()
