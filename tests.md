# Test cases

Each word is run through the input automaton. The language is ab followed by any number of a.

| Word | Accepted |
|------|----------|
| `ε` | no |
| `a` | no |
| `b` | no |
| `ab` | yes |
| `aba` | yes |
| `abaa` | yes |
| `ba` | no |
| `aab` | no |
| `abb` | no |
| `abab` | no |

Expected merge result: 5 states become 3, groups {0}, {1, 3}, {2, 4}.

Expected check line: `Same answer on all 63 words up to length 5: True`
