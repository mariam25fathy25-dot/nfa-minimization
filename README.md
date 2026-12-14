# NFA Minimization by Bisimulation (CS311)

Python implementation of the bisimulation-based minimization idea from:

> Björklund, J., Cleophas, L. **Aggregation-based minimization of finite state automata.**
> Acta Informatica 58, 177–194 (2021). https://doi.org/10.1007/s00236-019-00363-5

## What it does

- Takes a small NFA (5 states, alphabet {a, b}).
- Decides which states are bisimulation equivalent: same finality, and every move out of one state can be matched by a move out of the other, in both directions.
- Merges the equivalent states into groups and rebuilds a smaller automaton with the same language.
- Prints the original automaton, the groups, and the minimized automaton.
- Checks that both automata give the same answer on all 63 words up to length 5.

## How to run

```bash
python3 minimize_automata.py
```

No libraries are needed: standard library only.

## Sample output

```text
The input automaton (5 states):
    state | on a | on b | final
    -----+------+------+------
        0 | 1,3  | -    | no
        1 | -    | 2    | no
        2 | 2    | -    | yes
        3 | -    | 4    | no
        4 | 4    | -    | yes

Groups after merging (3 groups from 5 states):
    {0}
    {1, 3}
    {2, 4}

The minimized automaton (3 states):
    state | on a | on b | final
    -----+------+------+------
        0 | 1    | -    | no
        1 | -    | 2    | no
        2 | 2    | -    | yes

Same answer on all 63 words up to length 5: True
```

## Files

- `minimize_automata.py` — the whole program.

## Note on the implementation

The program computes the bisimulation relation directly with a recursive equivalence test and then merges the groups once. The paper computes the same relation by partition aggregation, merging incrementally, so that every intermediate automaton is already equivalent to the input. The result is the same coarsest bisimulation; the difference is how it is computed.
