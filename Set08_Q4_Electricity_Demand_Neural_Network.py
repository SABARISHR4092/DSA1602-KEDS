"""Set 8 - Q4: Electricity demand direction prediction with MLPClassifier.
Install: pip install numpy pandas scikit-learn
Synthetic five-year daily series is used because no dataset is supplied.
"""
import numpy as np,pandas as pd
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import classification_report,accuracy_score
rng=np.random.default_rng(42);n=5*365
dates=pd.date_range("2021-01-01",periods=n)
temp=25+7*np.sin(np.arange(n)*2*np.pi/365)+rng.normal(0,2,n)
humidity=rng.uniform(35,90,n);holiday=rng.integers(0,2,n)
demand=500+2*temp-.3*humidity-15*holiday+20*np.sin(np.arange(n)*2*np.pi/7)+rng.normal(0,10,n)
df=pd.DataFrame({"date":dates,"demand":demand,"temperature":temp,"humidity":humidity,"holiday":holiday})
df["ma7"]=df.demand.rolling(7).mean();df["ma30"]=df.demand.rolling(30).mean()
df["dayofweek"]=df.date.dt.dayofweek;df["prev_temp"]=df.temperature.shift(1);df["demand_change"]=df.demand.diff()
df["target"]=(df.demand.shift(-1)>df.demand).astype(int);df=df.dropna()
features=["ma7","ma30","dayofweek","prev_temp","demand_change","humidity","holiday"]
split=int(len(df)*.8);tr,te=df.iloc[:split],df.iloc[split:]
model=make_pipeline(StandardScaler(),MLPClassifier(hidden_layer_sizes=(64,32),activation="relu",alpha=.001,max_iter=500,early_stopping=True,random_state=42))
model.fit(tr[features],tr.target);pred=model.predict(te[features])
print("Accuracy:",accuracy_score(te.target,pred));print(classification_report(te.target,pred))
print("Note: sklearn MLPClassifier has no dropout layer; alpha regularization and early stopping are used.")
