# Terms are constants or variable names beginning with ?.
def substitute(term, subst):
    while term in subst:
        term = subst[term]
    return term

def unify(left, right, subst=None):
    subst = {} if subst is None else dict(subst)
    if len(left) != len(right):
        return None
    for a, b in zip(left, right):
        a, b = substitute(a, subst), substitute(b, subst)
        if a == b:
            continue
        if a.startswith("?"):
            subst[a] = b
        elif b.startswith("?"):
            subst[b] = a
        else:
            return None
    return subst

def resolve_unit(unit, clause):
    # Literal format: (positive, predicate, argument tuple).
    sign, pred, args = unit
    for i, (s, p, a) in enumerate(clause):
        if sign != s and pred == p:
            sub = unify(args, a)
            if sub is not None:
                return [(ss, pp, tuple(substitute(t, sub) for t in aa))
                        for j, (ss, pp, aa) in enumerate(clause) if j != i]
    return None

if __name__ == "__main__":
    # Human(x) -> Mortal(x); Human(socrates); negate Mortal(socrates).
    human = (True, "Human", ("socrates",))
    rule = [(False, "Human", ("?x",)), (True, "Mortal", ("?x",))]
    mortal = resolve_unit(human, rule)[0]
    result = resolve_unit(mortal, [(False, "Mortal", ("socrates",))])
    print("Theorem proved:", result == [])
