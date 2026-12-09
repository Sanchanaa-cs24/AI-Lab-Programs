
def unify(x, y, subs={}):
    if x == y:
        return subs

    if isinstance(x, str) and x.islower():
        subs[x] = y
        return subs

    if isinstance(y, str) and y.islower():
        subs[y] = x
        return subs

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0]:
            return None
        for a, b in zip(x[1:], y[1:]):
            subs = unify(a, b, subs)
            if subs is None:
                return None
        return subs

    return None

x = ('Knows', 'x', 'John')
y = ('Knows', 'Mary', 'John')

result = unify(x, y)

if result:
    print("Unification Successful")
    print("Substitution:", result)
else:
    print("Unification Failed")
