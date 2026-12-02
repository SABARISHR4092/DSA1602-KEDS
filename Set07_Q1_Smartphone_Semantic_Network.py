"""Set 7 - Q1: Directed semantic network for smartphone concepts.
Install: pip install networkx
"""
import networkx as nx
G=nx.DiGraph()
relations=[("Smartphone","Device","is-a"),("Smartphone","Battery","has-part"),
           ("Smartphone","Camera","has-part"),("Camera","Zoom","has-property"),
           ("Battery","Lithium-ion","type"),("Smartphone","Touchscreen","has-part")]
for source,target,label in relations:G.add_edge(source,target,relation=label)
print("Semantic network relationships:")
for u,v,d in G.edges(data=True):print(f"{u} --{d['relation']}--> {v}")
