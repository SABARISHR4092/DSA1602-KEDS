"""Set 10 - Q1: IF-THEN rules and forward chaining."""
facts={"dark_clouds","high_humidity"}
rules=[
    ({"dark_clouds","high_humidity"},"rain_likely"),
    ({"rain_likely"},"carry_umbrella")
]
print("Initial facts:",facts)
while True:
    new=[]
    for conditions,conclusion in rules:
        if conditions<=facts and conclusion not in facts:new.append(conclusion)
    if not new:break
    for fact in new:
        facts.add(fact);print("Inferred:",fact)
print("\nFinal knowledge base:",facts)
