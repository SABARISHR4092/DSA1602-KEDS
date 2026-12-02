"""Set 6 - Q2: Truth table for parking garage gate."""
from itertools import product
# R1: (CC AND TP)->GO; R2: LS->CC; facts TP and LS
def imp(a,b):return (not a) or b
models=[]
for CC,TP,LS,GO in product([False,True],repeat=4):
    if imp(CC and TP,GO) and imp(LS,CC) and TP and LS:
        models.append((CC,TP,LS,GO))
print("KB models (CC,TP,LS,GO):",models)
print("KB entails GO:",all(x[3] for x in models))
print("KB entails NOT GO:",all(not x[3] for x in models))
