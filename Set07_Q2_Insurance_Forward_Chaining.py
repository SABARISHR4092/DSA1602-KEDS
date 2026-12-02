"""Set 7 - Q2: Insurance claim forward chaining."""
facts={"valid_policy","reported_within_24h","police_report_filed","no_fraud_flag"}
rules=[
    ({"valid_policy","reported_within_24h"},"claim_admissible","R1"),
    ({"claim_admissible","police_report_filed"},"claim_verified","R2"),
    ({"claim_verified","no_fraud_flag"},"claim_approved","R3"),
    ({"claim_approved"},"release_payment","R4")
]
print("Initial facts:",facts)
changed=True
while changed:
    changed=False
    for conditions,conclusion,name in rules:
        if conditions<=facts and conclusion not in facts:
            facts.add(conclusion); print(name,"fired ->",conclusion); changed=True
print("\nAll derived facts:",facts)
print("Claim approved:", "claim_approved" in facts)
