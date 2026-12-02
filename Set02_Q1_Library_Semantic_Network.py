"""Set 2 - Q1: Library semantic network with 50 books and inherited properties.
Install: pip install networkx
"""
import networkx as nx
G = nx.DiGraph()
genres = ["Fantasy", "Mystery", "Science", "History", "Children"]
for genre in genres:
    G.add_node(genre, kind="genre")
G.nodes["Fantasy"]["suitable_for_children"] = True
G.nodes["Children"]["suitable_for_children"] = True
G.nodes["Mystery"]["suitable_for_children"] = False
for i in range(1, 51):
    genre = genres[(i-1) % len(genres)]
    book = f"Book_{i:02d}"
    author = f"Author_{(i-1)%10+1:02d}"
    G.add_node(book, kind="book", award_winning=(i % 7 == 0), translated=(i % 4 == 0))
    G.add_node(author, kind="author")
    G.add_edge(book, genre, relation="is-a")
    G.add_edge(book, author, relation="written-by")
    if i % 3 == 0: G.add_edge(book, f"Series_{(i-1)//3+1}", relation="part-of-series")
def inherited_property(book, prop):
    if G.nodes[book].get(prop) is not None: return G.nodes[book][prop]
    for _, genre, data in G.out_edges(book, data=True):
        if data.get("relation") == "is-a":
            return G.nodes[genre].get(prop, False)
    return False
print("Books loaded:", sum(G.nodes[n].get("kind") == "book" for n in G))
print("Fantasy/children-suitable books:")
for n, d in G.nodes(data=True):
    if d.get("kind") == "book" and inherited_property(n, "suitable_for_children"):
        print(n, "award-winning:", d["award_winning"], "translated:", d["translated"])
