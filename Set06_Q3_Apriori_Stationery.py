"""Set 6 - Q3: Apriori from scratch, support count >=2 and confidence >=70%."""
from itertools import combinations
transactions=[
 {"I1","I2","I5"},{"I2","I4"},{"I2","I3"},{"I1","I2","I4"},
 {"I1","I3"},{"I2","I3"},{"I1","I3"},{"I1","I2","I3","I5"},{"I1","I2","I3"}
]
MIN_SUPPORT=2; MIN_CONF=.70
def support_count(itemset):return sum(itemset<=t for t in transactions)
items=sorted(set.union(*transactions)); level=[frozenset([i]) for i in items]; frequent=[]
k=1
while level:
    current=[x for x in level if support_count(x)>=MIN_SUPPORT]
    if not current:break
    frequent.extend(current)
    print(f"\nFrequent itemsets L{k}:")
    for x in current:print(sorted(x),"support count:",support_count(x))
    candidates=set()
    for a,b in combinations(current,2):
        union=a|b
        if len(union)==k+1 and all(frozenset(s) in current for s in combinations(union,k)):
            candidates.add(union)
    level=sorted(candidates,key=lambda x:sorted(x)); k+=1
print("\nStrong association rules:")
for itemset in frequent:
    if len(itemset)<2:continue
    for n in range(1,len(itemset)):
        for left_tuple in combinations(itemset,n):
            left=frozenset(left_tuple); right=itemset-left
            conf=support_count(itemset)/support_count(left)
            supp=support_count(itemset)/len(transactions)
            lift=conf/(support_count(right)/len(transactions))
            if conf>=MIN_CONF:
                print(sorted(left),"->",sorted(right),f"support={supp:.3f}, confidence={conf:.3f}, lift={lift:.3f}")
