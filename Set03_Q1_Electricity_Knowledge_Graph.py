"""Set 3 - Q1: Electricity distribution knowledge graph and SPARQL.
Install: pip install rdflib
"""
from rdflib import Graph, Namespace, RDF, RDFS, Literal
g = Graph(); EX = Namespace("http://example.org/power/")
g.bind("ex", EX)
# Entity schema and sample network
entities = ["Gen_A", "Sub_A", "Transformer_A", "Feeder_A", "Area_A", "Area_B", "District_A"]
for e in entities: g.add((EX[e], RDF.type, EX.Entity))
g.add((EX.Gen_A, EX.feeds, EX.Sub_A))
g.add((EX.Sub_A, EX.contains, EX.Transformer_A))
g.add((EX.Transformer_A, EX.supplies, EX.Feeder_A))
g.add((EX.Feeder_A, EX.serves, EX.Area_A))
g.add((EX.Feeder_A, EX.serves, EX.Area_B))
g.add((EX.Sub_A, EX.locatedIn, EX.District_A))
query = """PREFIX ex: <http://example.org/power/>
SELECT ?area WHERE { ex:Sub_A (ex:feeds|^ex:feeds|ex:contains|ex:supplies|ex:serves)* ?area .
?area a ex:Entity . FILTER(STRSTARTS(STR(?area), "http://example.org/power/Area_")) }"""
print("Consumer areas depending on Sub_A:")
for row in g.query(query): print(row.area)
# Count feeders per consumer area
print("\nSingle points of failure:")
for area in [EX.Area_A, EX.Area_B]:
    feeders = set(g.subjects(EX.serves, area))
    if len(feeders) == 1: print(area.split("/")[-1], "served by only", len(feeders), "feeder(s)")
print("\nRDF triples:", len(g))
