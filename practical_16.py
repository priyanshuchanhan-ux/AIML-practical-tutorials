facts = {("Socrates", "is_a", "Human"), ("Human", "is_a", "Mammal"),
         ("Mammal", "is_a", "Animal"), ("Animal", "needs", "Food")}

def infer(initial):
    known = set(initial)
    while True:
        new = set()
        for a, rel, b in known:
            if rel == "is_a":
                for x, r, y in known:
                    if x == b and r in {"is_a", "needs"}:
                        new.add((a, r, y))
        if new <= known:
            return known
        known |= new

if __name__ == "__main__":
    for fact in sorted(infer(facts) - facts):
        print(fact)
