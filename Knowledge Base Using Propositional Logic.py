
def entails(kb, query):
    for p in [True, False]:
        for q in [True, False]:
            model = {'P': p, 'Q': q}

            if all(eval(x, {}, model) for x in kb):
                if not eval(query, {}, model):
                    return False
    return True

kb = ['P', 'P and Q']
query = 'Q'

print("Knowledge Base:", kb)
print("Query:", query)

if entails(kb, query):
    print("Query is Entailed by Knowledge Base")
else:
    print("Query is Not Entailed by Knowledge Base")