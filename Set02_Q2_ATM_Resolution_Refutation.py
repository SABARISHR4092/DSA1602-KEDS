"""Set 2 - Q2: Prove cash withdrawal C using resolution refutation."""
# Clauses: A -> B = not A OR B; B -> C = not B OR C; fact A; negate goal C.
clauses = [{ "not A", "B" }, {"not B", "C"}, {"A"}, {"not C"}]
def resolve(c1, c2):
    result = []
    for lit in c1:
        complement = lit[4:] if lit.startswith("not ") else "not " + lit
        if complement in c2:
            merged = (c1 - {lit}) | (c2 - {complement})
            result.append(merged)
    return result
print("Initial clauses:", clauses)
changed = True
while changed:
    changed = False
    new = []
    for i in range(len(clauses)):
        for j in range(i+1, len(clauses)):
            for resolvent in resolve(clauses[i], clauses[j]):
                if not resolvent and set() not in clauses:
                    clauses.append(set()); changed = True
                    print("Empty clause derived: contradiction")
                    break
                if resolvent not in clauses and resolvent not in new:
                    new.append(resolvent)
        if set() in clauses: break
    if new:
        clauses.extend(new); changed = True
    if set() in clauses: break
print("C is entailed:", set() in clauses)
