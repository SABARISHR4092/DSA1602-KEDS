"""Set 4 - Q4: Epsilon-greedy and UCB multi-armed bandit coupon agents."""
import numpy as np
rng=np.random.default_rng(42)
true_probs=np.array([.05,.08,.12,.16,.20])
N=5000
def epsilon_greedy(epsilon=.1):
    counts=np.zeros(5); rewards=np.zeros(5); history=[]
    for t in range(N):
        a=rng.integers(5) if rng.random()<epsilon else int(np.argmax(rewards/np.maximum(counts,1)))
        r=int(rng.random()<true_probs[a]); counts[a]+=1; rewards[a]+=r; history.append(r)
    return counts,rewards,sum(history)
def ucb():
    counts=np.zeros(5); rewards=np.zeros(5); total=0
    for t in range(N):
        if t<5: a=t
        else:
            means=rewards/counts
            bonus=np.sqrt(2*np.log(t+1)/counts)
            a=int(np.argmax(means+bonus))
        r=int(rng.random()<true_probs[a]); counts[a]+=1; rewards[a]+=r; total+=r
    return counts,rewards,total
for name,fn in [("Epsilon-greedy",epsilon_greedy),("UCB",ucb)]:
    c,r,total=fn()
    print(name,"\n pulls:",c.astype(int),"\n estimated rates:",np.round(r/np.maximum(c,1),3),"\n total redemptions:",total)
print("Hidden probabilities:",true_probs)
