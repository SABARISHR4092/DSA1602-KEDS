"""Set 3 - Q2: First-order term unification with five test pairs."""
import re
def parse(term):
    term = term.strip()
    m = re.fullmatch(r"([a-zA-Z_][\w]*)\((.*)\)", term)
    if not m: return term
    args, depth, current, parts = m.group(2), 0, "", []
    for ch in args:
        if ch == "," and depth == 0: parts.append(current.strip()); current = ""
        else:
            current += ch
            if ch == "(": depth += 1
            elif ch == ")": depth -= 1
    if current.strip(): parts.append(current.strip())
    return (m.group(1), [parse(x) for x in parts])
def is_var(x): return isinstance(x, str) and x[:1].isupper()
def occurs(v, x, sub):
    x = apply(x, sub)
    return v == x or (isinstance(x, tuple) and any(occurs(v, a, sub) for a in x[1]))
def apply(x, sub):
    if is_var(x) and x in sub: return apply(sub[x], sub)
    if isinstance(x, tuple): return (x[0], [apply(a, sub) for a in x[1]])
    return x
def unify(x, y, sub=None):
    if sub is None: sub = {}
    x, y = apply(x, sub), apply(y, sub)
    if x == y: return sub
    if is_var(x):
        if occurs(x, y, sub): return None
        sub[x] = y; return sub
    if is_var(y): return unify(y, x, sub)
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x[1]) == len(y[1]):
        for a,b in zip(x[1],y[1]):
            sub = unify(a,b,sub)
            if sub is None: return None
        return sub
    return None
tests = [
    ("borrowed(P,b204)", "borrowed(ravi,b204)"),
    ("wrote(X,ponniyin_selvan)", "wrote(kalki,ponniyin_selvan)"),
    ("likes(A,tea)", "likes(ravi,coffee)"),
    ("parent(X,Y)", "parent(mohan,nila)"),
    ("knows(X,friend(Y))", "knows(ravi,friend(anu))")
]
for a,b in tests:
    result = unify(parse(a), parse(b))
    print(f"{a}  and  {b}  =>", result if result is not None else "Not unifiable")
