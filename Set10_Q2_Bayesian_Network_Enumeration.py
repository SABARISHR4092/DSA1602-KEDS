"""Set 10 - Q2: Exact Bayesian-network inference by full enumeration.
Computes P(E | V=true, A=true), plus related queries.
"""
from itertools import product
P_E=.002;P_M=.005
P_S={(True,True):.97,(True,False):.92,(False,True):.85,(False,False):.002}
P_V={True:.85,False:.04};P_A={True:.95,False:.02}
rows=[]
for E,M,S,V,A in product([False,True],repeat=5):
    pE=P_E if E else 1-P_E
    pM=P_M if M else 1-P_M
    ps=P_S[(E,M)] if S else 1-P_S[(E,M)]
    pv=P_V[S] if V else 1-P_V[S]
    pa=P_A[S] if A else 1-P_A[S]
    rows.append((E,M,S,V,A,pE*pM*ps*pv*pa))
def probability(predicate):
    return sum(p for E,M,S,V,A,p in rows if predicate(E,M,S,V,A))
evidence=probability(lambda E,M,S,V,A:V and A)
joint=probability(lambda E,M,S,V,A:E and V and A)
print("P(V=true,A=true):",evidence)
print("P(E=true,V=true,A=true):",joint)
print("P(E | V,A):",joint/evidence)
print("P(M | V,A):",probability(lambda E,M,S,V,A:M and V and A)/evidence)
print("P(S | V,A):",probability(lambda E,M,S,V,A:S and V and A)/evidence)
print("P(E | V):",probability(lambda E,M,S,V,A:E and V)/probability(lambda E,M,S,V,A:V))
