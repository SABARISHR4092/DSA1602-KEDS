"""Set 1 - Q2: Truth-table entailment for greenhouse rules."""
from itertools import product
# R1: (L AND E) -> V; R2: H -> L; facts E and H
def implies(a, b): return (not a) or b
models = []
for L, E, H, V in product([False, True], repeat=4):
    kb = implies(L and E, V) and implies(H, L) and E and H
    if kb: models.append((L, E, H, V))
print("Models satisfying KB (L,E,H,V):")
for row in models: print(row)
entails_v = all(row[3] for row in models)
entails_not_v = all(not row[3] for row in models)
print("\nKB entails V:", entails_v)
print("KB entails NOT V:", entails_not_v)
