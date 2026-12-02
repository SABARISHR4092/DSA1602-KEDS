"""Set 8 - Q2: Backward chaining for car fault diagnosis."""
facts={"engine_wont_crank","dashboard_lights_off","headlights_dim"}
rules={
 "battery_dead":{"engine_wont_crank","dashboard_lights_off","headlights_dim"},
 "starter_fault":{"engine_wont_crank","dashboard_lights_on","clicking_sound"},
 "fuel_problem":{"engine_cranks","fuel_gauge_empty"}
}
def prove(goal):
    if goal in facts:return True
    if goal not in rules:return False
    return all(prove(f) for f in rules[goal])
for hypothesis in rules:
    print(hypothesis,":", "PROVED" if prove(hypothesis) else "NOT PROVED")
