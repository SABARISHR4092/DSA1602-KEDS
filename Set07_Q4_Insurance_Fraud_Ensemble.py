"""Set 7 - Q4: Ensemble motor-insurance fraud scoring.
Install: pip install numpy pandas scikit-learn
Synthetic labelled data is generated because no CSV is supplied.
"""
import numpy as np,pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import BaggingClassifier,RandomForestClassifier,AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report,roc_auc_score
rng=np.random.default_rng(4); n=2500
df=pd.DataFrame({"vehicle_age":rng.integers(0,20,n),"claim_amount":rng.lognormal(10,1,n),
 "policy_tenure":rng.integers(1,120,n),"past_claims":rng.poisson(1.2,n),
 "accident_type":rng.choice(["Minor","Major","Theft"],n),"days_to_report":rng.integers(0,30,n)})
logit=-4+.06*df.past_claims+.05*df.days_to_report+.00002*df.claim_amount+.5*(df.accident_type=="Theft")
prob=1/(1+np.exp(-logit));df["Fraud"]=(rng.random(n)<prob).astype(int)
df["claim_amount"]=df.claim_amount.clip(upper=df.claim_amount.quantile(.99))
X=df.drop(columns="Fraud");y=df.Fraud
num=X.select_dtypes(include="number").columns.tolist();cat=["accident_type"]
prep=ColumnTransformer([("num",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),num),
                        ("cat",make_pipeline(SimpleImputer(strategy="most_frequent"),OneHotEncoder(handle_unknown="ignore")),cat)])
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,stratify=y,random_state=42)
models={"Bagging":BaggingClassifier(estimator=DecisionTreeClassifier(max_depth=5),n_estimators=50,random_state=42),
        "Random Forest":RandomForestClassifier(n_estimators=150,class_weight="balanced",random_state=42),
        "AdaBoost":AdaBoostClassifier(n_estimators=100,random_state=42)}
for name,model in models.items():
    pipe=make_pipeline(prep,model);pipe.fit(Xtr,ytr);pred=pipe.predict(Xte)
    print("\n",name,"\n",classification_report(yte,pred,zero_division=0))
    print("ROC-AUC:",round(roc_auc_score(yte,pipe.predict_proba(Xte)[:,1]),3))
