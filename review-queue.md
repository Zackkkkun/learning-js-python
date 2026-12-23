# Spaced-Repetition Review Queue

Track older topics, tricky concepts, and past mistakes here so **THE SYSTEM** can target your warm-ups and quizzes.

## Active Review Topics

| Topic | Phase | Last Practiced | Next Review | Notes / Watch Out For |
| :--- | :--- | :--- | :--- | :--- |
| Dictionaries & `.get()` / `.items()` | Phase 2 (Day 10) | 2026-12-23 | 2026-12-27 | Safe key lookup vs `KeyError`, iterating keys vs items |
| List & Dict Comprehensions | Phase 2 (Day 12) | 2026-12-23 | 2026-12-26 | Filter (`if` at end), `{k: v for k, v in d.items()}`, don't overwrite function parameters |
| Exception handling (`try`/`except`) | Phase 1 (Day 08) | 2026-11-06 | Due now | Catching specific exceptions (`ValueError`, `ZeroDivisionError`) instead of bare `except` |
| Variable scope (`local` vs `global`) | Phase 1 (Day 07) | 2026-11-06 | Due now | Returning values from functions instead of mutating globals |
| Functions & `return` vs `print` | Phase 1 (Day 08) | 2026-11-06 | Due now | Composing functions using returned values |
| `while` loops & exit conditions | Phase 1 (Day 07) | 2026-10-31 | Due now | Avoiding infinite loops and validating user input |

## Mistake & Gotcha Log
*(Add 1 line whenever you hit a tricky bug during practice so you remember how you fixed it.)*

- **Example:** `set.remove(x)` raises `KeyError` if `x` is missing; use `set.discard(x)` when you aren't sure `x` is in the set.
