"""Set 4 - Q3: Scaling, equal-depth binning, encoding and KNN comparison.
Install: pip install numpy pandas scikit-learn
"""
import numpy as np, pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler, OneHotEncoder, KBinsDiscretizer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
v=np.array([150,250,450,700,900],dtype=float)
print("Vector:",v)
print("Min-max:",MinMaxScaler().fit_transform(v.reshape(-1,1)).ravel())
print("Z-score:",StandardScaler().fit_transform(v.reshape(-1,1)).ravel())
print("Decimal scaling:",v/(10**len(str(int(max(abs(v)))))))
hours=np.array([5,9,12,18,20,22,27,30,36])
bins=np.array_split(np.sort(hours),3)
print("\nEqual-depth bins:",[b.tolist() for b in bins])
print("Smoothed by bin mean:",[np.full(len(b),b.mean()).tolist() for b in bins])
print("KBins:",KBinsDiscretizer(n_bins=3,encode="ordinal",strategy="quantile").fit_transform(hours.reshape(-1,1)).ravel())
# 600 synthetic learners with numerical age/study and categorical country/plan
Xn,y=make_classification(n_samples=600,n_features=4,n_informative=3,n_redundant=0,random_state=42)
rng=np.random.default_rng(42)
df=pd.DataFrame(Xn,columns=["age","study_minutes","activity","score"])
df["country"]=rng.choice(["India","USA","UK"],600); df["plan"]=rng.choice(["Free","Premium"],600)
X_train,X_test,y_train,y_test=train_test_split(df,y,test_size=.25,random_state=42,stratify=y)
num=["age","study_minutes","activity","score"]; cat=["country","plan"]
pre=ColumnTransformer([("num",StandardScaler(),num),("cat",OneHotEncoder(handle_unknown="ignore"),cat)])
model=make_pipeline(pre,KNeighborsClassifier(n_neighbors=5))
model.fit(X_train,y_train)
print("\nKNN accuracy with preprocessing:",accuracy_score(y_test,model.predict(X_test)))
