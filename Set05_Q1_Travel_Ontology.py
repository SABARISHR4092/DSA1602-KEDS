"""Set 5 - Q1: Travel-interest ontology.
Install: pip install owlready2
"""
try:
    from owlready2 import *
    onto=get_ontology("http://example.org/travel.owl")
    with onto:
        class Interest(Thing): pass
        class AdventureInterest(Interest): pass
        class CulturalInterest(Interest): pass
        class WaterSport(AdventureInterest): pass
        class ScubaDiving(WaterSport): pass
        class TourPackage(Thing): pass
        class Traveller(Thing): pass
        class hasInterest(ObjectProperty):
            domain=[Traveller]; range=[Interest]
        class offersActivity(ObjectProperty):
            domain=[TourPackage]; range=[Interest]
        trekking=AdventureInterest("Trekking")
        hiking=AdventureInterest("Hiking")
        package=TourPackage("Mountain_Tour"); package.offersActivity=[hiking]
        person=Traveller("Traveller_A"); person.hasInterest=[trekking]
    print("Classes:",[c.name for c in onto.classes()])
    print("Synonym map: trekking -> hiking")
    synonyms={"trekking":"hiking","scuba diving":"scuba"}
    print("Traveller interests:",[x.name for x in person.hasInterest])
    print("Package activities:",[x.name for x in package.offersActivity])
except ImportError:
    print("Install owlready2: pip install owlready2")
    hierarchy={"Interest":["AdventureInterest","CulturalInterest"],"AdventureInterest":["WaterSport"],"WaterSport":["ScubaDiving"]}
    synonyms={"trekking":"hiking"}
    print(hierarchy); print("Synonyms:",synonyms)
