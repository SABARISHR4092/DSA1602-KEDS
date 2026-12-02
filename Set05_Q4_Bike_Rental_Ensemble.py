"""Set 5 - Q4: Time-series bike rental forecasting with tree ensembles.
Install: pip install numpy pandas scikit-learn
Synthetic 60-station, two-year dataset used because source data is not supplied.
"""
import numpy as np,pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor,GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
rng=np.random.default_rng(42)
dates=pd.date_range("2024-01-01",periods=730)
frames=[]
for s in range(1,61):
    temp=18+10*np.sin(np.arange(730)*2*np.pi/365)+rng.normal(0,3,730)
    rentals=np.maximum(0,100+3*temp+20*np.sin(np.arange(730)*2*np.pi/7)+rng.normal(0,15,730))
    frames.append(pd.DataFrame({"station_id":s,"date":dates,"holiday":rng.integers(0,2,730),"temperature":temp,
                                "humidity":rng.uniform(30,90,730),"wind_speed":rng.uniform(0,25,730),"rentals":rentals}))
df=pd.concat(frames).sort_values(["station_id","date"])
df["month"]=df.date.dt.month; df["dayofweek"]=df.date.dt.dayofweek
df["lag_rentals"]=df.groupby("station_id").rentals.shift(1)
df["rolling_mean"]=df.groupby("station_id").rentals.transform(lambda x:x.shift(1).rolling(7).mean())
df=df.dropna()
cut=df.date.quantile(.8); train=df[df.date<=cut]; test=df[df.date>cut]
features=["station_id","holiday","temperature","humidity","wind_speed","month","dayofweek","lag_rentals","rolling_mean"]
for name,model in [("Decision Tree",DecisionTreeRegressor(random_state=42)),("Random Forest",RandomForestRegressor(n_estimators=100,random_state=42,n_jobs=-1)),("Gradient Boosting",GradientBoostingRegressor(random_state=42))]:
    model.fit(train[features],train.rentals); pred=model.predict(test[features])
    print(name,"MAE",round(mean_absolute_error(test.rentals,pred),2),"RMSE",round(mean_squared_error(test.rentals,pred)**.5,2),"R2",round(r2_score(test.rentals,pred),3))
