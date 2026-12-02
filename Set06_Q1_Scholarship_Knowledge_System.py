"""Set 6 - Q1: Scholarship eligibility with forward and backward chaining.
Illustrative policy thresholds are stated here because no policy document is included.
"""
RULES=[
    ({"income_ok","marks_ok","attendance_ok","discipline_clear","activity_ok"},"award"),
    ({"income_ok","marks_ok","attendance_ok"},"refer"),
    ({"income_high"},"reject"),
    ({"marks_low"},"reject"),
]
def derive(facts):
    facts=set(facts); changed=True
    while changed:
        changed=False
        for conditions,conclusion in RULES:
            if conditions<=facts and conclusion not in facts:
                facts.add(conclusion); print("Forward rule:",conditions,"=>",conclusion); changed=True
    return facts
def prove(goal,facts):
    if goal in facts:return True
    return any(conclusion==goal and conditions<=facts for conditions,conclusion in RULES)
if __name__=="__main__":
    income=float(input("Family income: "))
    marks=float(input("Marks percentage: "))
    attendance=float(input("Attendance percentage: "))
    category=input("Category (general/reserved): ").lower()
    disciplinary=input("Any disciplinary record? (yes/no): ").lower()
    activity=float(input("Extracurricular score (0-100): "))
    facts=set()
    if income<=250000 or category=="reserved": facts.add("income_ok")
    else: facts.add("income_high")
    if marks>=80:facts.add("marks_ok")
    else:facts.add("marks_low")
    if attendance>=85:facts.add("attendance_ok")
    if disciplinary=="no":facts.add("discipline_clear")
    if activity>=60:facts.add("activity_ok")
    result=derive(facts)
    decision="Award" if "award" in result else "Reject" if "reject" in result else "Refer to Committee" if "refer" in result else "Refer to Committee"
    print("Decision:",decision)
    print("Backward chaining: Is eligible?",prove("award",facts))
