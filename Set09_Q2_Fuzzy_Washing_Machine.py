"""Set 9 - Q2: Mamdani fuzzy inference for washing-machine wash time.
Install: pip install scikit-fuzzy numpy
Includes a pure-Python fallback if scikit-fuzzy is unavailable.
"""
import numpy as np
try:
    import skfuzzy as fuzz
    from skfuzzy import control as ctrl
    dirt=ctrl.Antecedent(np.arange(0,101,1),"dirt")
    load=ctrl.Antecedent(np.arange(0,10.1,.1),"load")
    wash=ctrl.Consequent(np.arange(0,61,1),"wash")
    dirt["low"]=fuzz.trimf(dirt.universe,[0,0,50]);dirt["medium"]=fuzz.trimf(dirt.universe,[25,50,75]);dirt["high"]=fuzz.trimf(dirt.universe,[50,100,100])
    load["light"]=fuzz.trimf(load.universe,[0,0,6]);load["heavy"]=fuzz.trimf(load.universe,[4,10,10])
    wash["short"]=fuzz.trimf(wash.universe,[0,0,30]);wash["medium"]=fuzz.trimf(wash.universe,[15,30,45]);wash["long"]=fuzz.trimf(wash.universe,[30,60,60])
    rules=[ctrl.Rule(dirt["low"]&load["light"],wash["short"]),ctrl.Rule(dirt["low"]&load["heavy"],wash["short"]),
           ctrl.Rule(dirt["medium"]&load["light"],wash["medium"]),ctrl.Rule(dirt["medium"]&load["heavy"],wash["long"]),
           ctrl.Rule(dirt["high"]&load["light"],wash["long"]),ctrl.Rule(dirt["high"]&load["heavy"],wash["long"])]
    system=ctrl.ControlSystem(rules)
    for d,l in [(10,2),(50,6),(90,8)]:
        sim=ctrl.ControlSystemSimulation(system);sim.input["dirt"]=d;sim.input["load"]=l;sim.compute()
        print(f"Dirt={d}%, load={l}kg -> wash time={sim.output['wash']:.2f} minutes")
except ImportError:
    print("Install scikit-fuzzy for full Mamdani system: pip install scikit-fuzzy")
    # Crisp rule-based fallback aligned with the given rules
    def classify_dirt(d):return "low" if d<33 else "medium" if d<67 else "high"
    def classify_load(l):return "light" if l<5 else "heavy"
    rules={("low","light"):15,("low","heavy"):15,("medium","light"):30,
           ("medium","heavy"):45,("high","light"):45,("high","heavy"):45}
    for d,l in [(10,2),(50,6),(90,8)]:
        print(d,l,"=>",rules[(classify_dirt(d),classify_load(l))],"minutes (crisp representative)")
