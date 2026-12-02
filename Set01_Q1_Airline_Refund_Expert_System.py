# 12 Production Rules: (Priority/Salience, Rule_ID, Condition, Decision, Reason)
RULES = [
    (
        100,
        "R1",
        lambda r: r["reason"] == "airline_cancelled",
        "APPROVE",
        "Airline cancelled flight",
    ),
    (
        95,
        "R2",
        lambda r: r["claims"] >= 5,
        "ESCALATE",
        "High past refund claims (>=5)",
    ),
    (
        90,
        "R3",
        lambda r: r["reason"] == "medical" and r["price"] <= 1000,
        "APPROVE",
        "Medical emergency <= $1000",
    ),
    (
        90,
        "R4",
        lambda r: r["reason"] == "medical" and r["price"] > 1000,
        "ESCALATE",
        "Medical emergency > $1000 needs proof",
    ),
    (
        85,
        "R5",
        lambda r: r["hours"] < 2 and r["fare"] != "First",
        "REJECT",
        "Cancelled <2h before departure",
    ),
    (
        80,
        "R6",
        lambda r: r["fare"] == "First" and r["hours"] >= 1,
        "APPROVE",
        "First class flexible refund",
    ),
    (
        75,
        "R7",
        lambda r: r["fare"] == "Business" and r["hours"] >= 12,
        "APPROVE",
        "Business class >= 12h early",
    ),
    (
        70,
        "R8",
        lambda r: r["fare"] == "Basic" and r["hours"] < 24,
        "REJECT",
        "Basic fare non-refundable <24h",
    ),
    (
        65,
        "R9",
        lambda r: r["tier"] in ["Gold", "Platinum"] and r["hours"] >= 6,
        "APPROVE",
        "Loyalty tier waiver (>=6h)",
    ),
    (
        60,
        "R10",
        lambda r: r["price"] > 1500 and r["fare"] == "Economy",
        "ESCALATE",
        "High-value Economy ticket",
    ),
    (
        50,
        "R11",
        lambda r: r["fare"] == "Economy"
        and r["hours"] >= 48
        and r["claims"] == 0,
        "APPROVE",
        "Early clean Economy request",
    ),
    (10, "R12", lambda r: True, "REJECT", "Default policy fallback"),
]


def evaluate_refund(req):
    # Match & Conflict Resolution (sort by highest priority/salience)
    matched = sorted(
        [rule for rule in RULES if rule[2](req)],
        key=lambda x: x[0],
        reverse=True,
    )
    winner = matched[0]
    print(f"Request: {req}")
    print(f"Fired Rules : {[r[1] for r in matched]}")
    print(f"Decision    : {winner[3]} (via {winner[1]}: {winner[4]})\n")


evaluate_refund({
    "fare": "Business",
    "hours": 24,
    "reason": "personal",
    "price": 800,
    "tier": "Gold",
    "claims": 5,
})
evaluate_refund({
    "fare": "Economy",
    "hours": 72,
    "reason": "personal",
    "price": 350,
    "tier": "Platinum",
    "claims": 0,
})