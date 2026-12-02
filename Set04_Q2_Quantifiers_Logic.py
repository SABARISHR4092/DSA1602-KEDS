"""Set 4 - Q2: Evaluate first-order statements and quantifier duality."""
employees=["Kavin","Latha","Mohan","Nila"]
assigned={"Kavin":{"Alpha","Beta"},"Latha":{"Alpha"},"Mohan":{"Beta"},"Nila":{"Alpha","Beta"}}
trained={"Kavin","Latha","Nila"}
scores={("Kavin","Beta"):88,("Mohan","Beta"):72,("Nila","Beta"):95}
S1=all(("Alpha" not in assigned[x]) or (x in trained) for x in employees)
S2=any("Beta" in assigned[x] and scores.get((x,"Beta"),-1)>=90 for x in employees)
S3=all(len(assigned[x])>0 for x in employees)
S4=not any("Alpha" in assigned[x] and x not in trained for x in employees)
S5=all(("Beta" not in assigned[x]) or scores.get((x,"Beta"),-1)>=80 for x in employees)
for name,value in [("S1",S1),("S2",S2),("S3",S3),("S4",S4),("S5",S5)]:
    print(name, "=", value)
# Quantifier duality: not(for all x P(x)) == exists x not P(x)
P=lambda x: x in trained
lhs=not all(P(x) for x in employees)
rhs=any(not P(x) for x in employees)
print("\nQuantifier duality verified:",lhs==rhs,"(not forall P == exists not P)")
