"""Set 5 - Q2: Modus Ponens and Modus Tollens inference."""
rules=[("PumpOn","TankFilling"),("TankFilling","TapsHaveWater"),("TapsHaveWater","GardenWatered")]
def forward_chain(facts):
    facts=set(facts); changed=True
    while changed:
        changed=False
        for a,b in rules:
            if a in facts and b not in facts:
                facts.add(b); print(f"Modus Ponens: {a} -> {b}"); changed=True
    return facts
print("(a) Pump is ON:")
print("Inferred facts:",forward_chain({"PumpOn"}))
# MT: if A -> B and not B, infer not A; propagate backwards
print("\n(b) Garden is NOT watered:")
facts={"NOT GardenWatered"}
for a,b in reversed(rules):
    if f"NOT {b}" in facts:
        facts.add(f"NOT {a}")
        print(f"Modus Tollens: {a} -> {b}, and NOT {b}; infer NOT {a}")
print("Inferred facts:",facts)
