"""Set 10 - Q3: Entropy, Gini, information gain, decision tree and Naive Bayes."""
import math,pandas as pd
from collections import Counter
from sklearn.tree import DecisionTreeClassifier,export_text
from sklearn.naive_bayes import CategoricalNB
from sklearn.preprocessing import OrdinalEncoder,LabelEncoder
data=[
("Sunny","Hot","High","Weak","No"),("Sunny","Hot","High","Strong","No"),
("Cloudy","Hot","High","Weak","Yes"),("Rainy","Mild","High","Weak","Yes"),
("Rainy","Cool","Normal","Weak","Yes"),("Rainy","Cool","Normal","Strong","No"),
("Cloudy","Cool","Normal","Strong","Yes"),("Sunny","Mild","High","Weak","No"),
("Sunny","Cool","Normal","Weak","Yes"),("Rainy","Mild","Normal","Weak","Yes"),
("Sunny","Mild","Normal","Strong","Yes"),("Cloudy","Mild","High","Strong","Yes"),
("Cloudy","Hot","Normal","Weak","Yes"),("Rainy","Mild","High","Strong","No")]
df=pd.DataFrame(data,columns=["Weather","Temp","Humidity","Wind","Spray"])
def entropy(labels):
    n=len(labels);return -sum((c/n)*math.log2(c/n) for c in Counter(labels).values())
def gini(labels):
    n=len(labels);return 1-sum((c/n)**2 for c in Counter(labels).values())
def information_gain(frame,feature,target="Spray"):
    parent=entropy(frame[target]);weighted=0
    for _,group in frame.groupby(feature):
        weighted+=len(group)/len(frame)*entropy(group[target])
    return parent-weighted
print("Entropy(S):",round(entropy(df.Spray),4))
print("Gini(S):",round(gini(df.Spray),4))
gains={c:information_gain(df,c) for c in ["Weather","Temp","Humidity","Wind"]}
print("Information gain:",gains)
root=max(gains,key=gains.get);print("Root attribute:",root)
X=df[["Weather","Temp","Humidity","Wind"]];y=df.Spray
enc=OrdinalEncoder();Xe=enc.fit_transform(X);le=LabelEncoder();ye=le.fit_transform(y)
tree=DecisionTreeClassifier(criterion="entropy",random_state=42).fit(Xe,ye)
print("\nDecision tree rules:\n",export_text(tree,feature_names=list(X.columns)))
# CategoricalNB with Laplace smoothing alpha=1
nb=CategoricalNB(alpha=1).fit(Xe,ye)
case=pd.DataFrame([["Sunny","Cool","High","Strong"]],columns=X.columns)
case_e=enc.transform(case)
print("Naive Bayes case (Sunny, Cool, High, Strong):",le.inverse_transform(nb.predict(case_e))[0])
print("Class probabilities:",dict(zip(le.classes_,nb.predict_proba(case_e)[0].round(4))))
