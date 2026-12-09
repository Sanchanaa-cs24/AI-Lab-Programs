
def forward_chaining(kb, query):
    facts = set(kb)

    rules = [
        (["Human(x)"], "Mortal(x)")
    ]

    changed = True
    while changed:
        changed = False

        for conditions, conclusion in rules:
            for fact in list(facts):
                if conditions[0].replace("x", fact[6:-1]) == fact:
                    new = conclusion.replace("x", fact[6:-1])
                    if new not in facts:
                        facts.add(new)
                        changed = True

    print("Knowledge Base:", kb)
    print("Derived Facts:", facts)

    if query in facts:
        print("Query Proved:", query)
    else:
        print("Query Not Proved")

kb = ["Human(John)"]
query = "Mortal(John)"

forward_chaining(kb, query)
