
def resolution(kb, query):
    clauses = kb + [["~" + query]]
    print("Initial Clauses:", clauses)

    new = []

    while True:
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                for a in clauses[i]:
                    for b in clauses[j]:
                        if a == "~" + b or b == "~" + a:
                            resolvent = (set(clauses[i]) - {a}) | (set(clauses[j]) - {b})

                            if not resolvent:
                                print("Empty Clause Found!")
                                print("Query Proved:", query)
                                return

                            new.append(list(resolvent))

        if all(set(c) in [set(x) for x in clauses] for c in new):
            print("Query Not Proved")
            return

        clauses.extend(new)
        new = []

kb = [
    ["~Human(Socrates)", "Mortal(Socrates)"],
    ["Human(Socrates)"]
]

query = "Mortal(Socrates)"

resolution(kb, query)
