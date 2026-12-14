from itertools import product
LETTERS = ['a', 'b']
DELTA = {0: {'a': {1, 3}}, 1: {'b': {2}}, 2: {'a': {2}}, 3: {'b': {4}}, 4: {'a': {4}}}
FINAL = {2, 4}
def equivalent(p, q, known):
    if p == q:
        return True
    key = (min(p, q), max(p, q))
    if key in known:
        return known[key]
    known[key] = True
    same = (p in FINAL) == (q in FINAL)
    for a in LETTERS:
        left, right = DELTA[p].get(a, set()), DELTA[q].get(a, set())
        same = same and all(any(equivalent(x, y, known) for y in right) for x in left)
        same = same and all(any(equivalent(x, y, known) for x in left) for y in right)
    known[key] = same
    return same
def rebuild(groups):
    index = {q: i for i, g in enumerate(groups) for q in g}
    delta = {i: {a: {index[q] for q in set().union(*[DELTA[x].get(a, set()) for x in g])}
                 for a in LETTERS}
             for i, g in enumerate(groups)}
    return delta, {i for i, g in enumerate(groups) if g[0] in FINAL}
def accepts(delta, finals, word):
    states = {0}
    for ch in word:
        states = set().union(*[delta[s].get(ch, set()) for s in states])
    return bool(states & finals)
def show_table(title, delta, finals):
    print()
    print(title)
    print('    state | on a | on b | final')
    print('    -----+------+------+------')
    for s in sorted(delta):
        on_a = ','.join(str(x) for x in sorted(delta[s].get('a', set()))) or '-'
        on_b = ','.join(str(x) for x in sorted(delta[s].get('b', set()))) or '-'
        print('    %5d | %-4s | %-4s | %s' % (s, on_a, on_b, 'yes' if s in finals else 'no'))
def main():
    known, groups = {}, []
    for q in sorted(DELTA):
        for g in groups:
            if equivalent(q, g[0], known):
                g.append(q)
                break
        else:
            groups.append([q])
    delta, finals = rebuild(groups)
    show_table('The input automaton (%d states):' % len(DELTA), DELTA, FINAL)
    print('\nGroups after merging (%d groups from %d states):' % (len(groups), len(DELTA)))
    for g in groups:
        print('    {%s}' % ', '.join(str(q) for q in g))
    show_table('The minimized automaton (%d states):' % len(delta), delta, finals)
    words = [''.join(w) for n in range(6) for w in product(LETTERS, repeat=n)]
    same = all(accepts(DELTA, FINAL, w) == accepts(delta, finals, w) for w in words)
    print('\nSame answer on all %d words up to length 5: %s' % (len(words), same))
main()
