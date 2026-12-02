"""Set 9 - Q4: Per-machine feature engineering and Isolation Forest anomaly detection.
Install: pip install numpy pandas scikit-learn matplotlib
"""
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
rng=np.random.default_rng(42);n=1500
df=pd.DataFrame({"machine_id":np.repeat(["M1","M2","M3"],n//3),
 "temperature":rng.normal(70,5,n),"vibration":rng.normal(3,0.5,n),
 "pressure":rng.normal(100,8,n),"motor_rpm":rng.normal(1500,80,n),
 "power":rng.normal(12,1.5,n)})
# Inject abnormal readings
idx=rng.choice(n,25,replace=False);df.loc[idx,"temperature"]+=rng.uniform(20,35,25)
df.loc[idx,"vibration"]+=rng.uniform(2,4,25)
for col in ["temperature","vibration","pressure","motor_rpm","power"]:
    df[col+"_rolling_mean"]=df.groupby("machine_id")[col].transform(lambda s:s.rolling(10,min_periods=1).mean())
    df[col+"_rolling_std"]=df.groupby("machine_id")[col].transform(lambda s:s.rolling(10,min_periods=2).std()).fillna(0)
features=[c for c in df.columns if c not in ["machine_id"]]
model=IsolationForest(contamination=.02,random_state=42)
df["anomaly_score"]=model.fit_predict(df[features]);df["is_anomaly"]=df.anomaly_score==-1
print(df[df.is_anomaly].head(10).to_string(index=False))
print("Total anomalies:",df.is_anomaly.sum())
plt.figure(figsize=(9,4));plt.scatter(df.index,df.temperature,c=df.is_anomaly,s=10);plt.xlabel("Reading");plt.ylabel("Temperature");plt.title("Machine Temperature Anomalies");plt.show()
