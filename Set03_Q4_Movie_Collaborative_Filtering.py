"""Set 3 - Q4: User- and item-based collaborative filtering.
Install: pip install pandas numpy scikit-learn
Uses generated ratings if no CSV is provided. Optional CSV columns: userId,movieId,rating.
"""
import os, numpy as np, pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
if os.path.exists("ratings.csv"):
    ratings = pd.read_csv("ratings.csv")
else:
    rng=np.random.default_rng(7)
    ratings=pd.DataFrame([(u,m,float(rng.integers(1,6))) for u in range(1,81) for m in range(1,61) if rng.random()<.12],
                         columns=["userId","movieId","rating"])
matrix=ratings.pivot_table(index="userId",columns="movieId",values="rating")
sparsity=1-matrix.notna().sum().sum()/(matrix.shape[0]*matrix.shape[1])
print("Matrix shape:",matrix.shape,"Sparsity:",round(sparsity*100,2),"%")
filled=matrix.fillna(0)
# User-based prediction for a selected user
user_sim=cosine_similarity(filled); user_sim=pd.DataFrame(user_sim,index=filled.index,columns=filled.index)
def user_recommend(user, top_n=5):
    weighted=user_sim.loc[user].drop(user)
    numerator=filled.T.dot(weighted)
    denominator=filled.notna().T.dot(weighted.abs()).replace(0,np.nan)
    pred=numerator/denominator
    pred=pred.drop(index=matrix.loc[user].dropna().index,errors="ignore")
    return pred.sort_values(ascending=False).head(top_n)
# Item-based: similarities between movie columns
item_sim=pd.DataFrame(cosine_similarity(filled.T),index=filled.columns,columns=filled.columns)
def item_recommend(user, top_n=5):
    rated=matrix.loc[user].dropna()
    scores=item_sim[rated.index].dot(rated.values)/item_sim[rated.index].sum(axis=1).replace(0,np.nan)
    scores=scores.drop(index=rated.index,errors="ignore")
    return scores.sort_values(ascending=False).head(top_n)
uid=matrix.index[0]
print("\nUser-based recommendations for",uid,"\n",user_recommend(uid))
print("\nItem-based recommendations for",uid,"\n",item_recommend(uid))
