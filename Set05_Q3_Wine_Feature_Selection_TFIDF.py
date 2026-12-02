"""Set 5 - Q3: Feature engineering, hand TF-IDF, and feature selection.
Install: pip install numpy pandas scikit-learn
"""
import numpy as np, pandas as pd, math
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_classif, RFE, SelectFromModel
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import TfidfVectorizer
# Example timestamp and ratio features
df_dates=pd.DataFrame({"bottled_at":pd.to_datetime(["2024-01-05","2024-05-16","2024-11-22"])})
df_dates["day"]=df_dates.bottled_at.dt.day; df_dates["month"]=df_dates.bottled_at.dt.month
df_dates["weekday"]=df_dates.bottled_at.dt.day_name()
print("Date features:\n",df_dates)
wine=load_wine(); X=pd.DataFrame(wine.data,columns=wine.feature_names); y=wine.target
X["alcohol_to_malic_ratio"]=X["alcohol"]/X["malic_acid"]
notes=["fruity fresh apple aroma","rich oak spicy aroma","fresh citrus floral notes"]
tokens=[x.split() for x in notes]; vocab=sorted(set(w for doc in tokens for w in doc))
N=len(notes); print("\nHand TF-IDF (raw term frequency * smoothed IDF):")
for doc in tokens:
    vals={}
    for term in vocab:
        tf=doc.count(term)/len(doc)
        dfreq=sum(term in d for d in tokens)
        idf=math.log((1+N)/(1+dfreq))+1
        if tf: vals[term]=round(tf*idf,3)
    print(vals)
vec=TfidfVectorizer(); print("\nTfidfVectorizer:\n",vec.fit_transform(notes).toarray().round(3))
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
methods={
 "Filter SelectKBest":SelectKBest(f_classif,k=8),
 "Wrapper RFE":RFE(LogisticRegression(max_iter=3000),n_features_to_select=8),
 "Embedded L1":SelectFromModel(LogisticRegression(penalty="l1",solver="liblinear",C=.1,max_iter=3000)),
}
for name,selector in methods.items():
    pipe=make_pipeline(StandardScaler(),selector,LogisticRegression(max_iter=3000))
    pipe.fit(Xtr,ytr); print(name,"features:",pipe[1].get_support().sum(),"accuracy:",round(accuracy_score(yte,pipe.predict(Xte)),3))
rf=RandomForestClassifier(random_state=42).fit(Xtr,ytr)
print("Tree feature importances:",sorted(zip(X.columns,rf.feature_importances_),key=lambda x:-x[1])[:8])
