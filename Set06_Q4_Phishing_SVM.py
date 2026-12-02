"""Set 6 - Q4: Imbalanced phishing detection with linear and RBF SVC.
Install: pip install numpy scikit-learn
A manageable synthetic sample is used instead of generating 500,000 x 40 rows.
"""
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report,confusion_matrix,roc_auc_score
X,y=make_classification(n_samples=12000,n_features=40,n_informative=12,n_redundant=5,
                        weights=[.99,.01],random_state=42)
print("Class counts:",dict(zip(*np.unique(y,return_counts=True))))
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,stratify=y,random_state=42)
for kernel in ["linear","rbf"]:
    model=make_pipeline(StandardScaler(),SVC(kernel=kernel,class_weight="balanced",probability=True,random_state=42))
    model.fit(Xtr,ytr); pred=model.predict(Xte); prob=model.predict_proba(Xte)[:,1]
    print("\nKernel:",kernel,"\n",confusion_matrix(yte,pred),"\n",classification_report(yte,pred,zero_division=0))
    print("ROC-AUC:",roc_auc_score(yte,prob))
