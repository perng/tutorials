# Type Theories

[Read the 20-page tutorial](type-theories.pdf) · [Open the LaTeX source](main.tex)

Picking an item from an ordered pair is easy. Take the first one. What
happens if you remove the order and keep only the knowledge that an item
exists? This question runs through 16 lessons on proofs, programs, and paths.

The examples assume familiarity with functions, sets, and basic logic.
The lessons introduce the programming notation and geometry as needed.

| Pages | Lessons | Source |
| --- | --- | --- |
| 2–5 | Typing judgments, lambda calculus, Curry–Howard, and constructive logic | [Types and logic](01-logic.tex) |
| 6–8 | Dependent sums and products, witnesses, and Martin-Löf type theory | [Dependent types](02-dependence.tex) |
| 9–11 | Two kinds of equality, path induction, and safe indexing | [Equality and data](03-equality.tex) |
| 12–17 | Homotopy type theory, univalence, the circle, and a comparison of theories | [Homotopy and related theories](04-homotopy.tex) |
| 18–19 | Worked solutions to all 16 exercises | [Solutions](05-solutions.tex) |
| 20 | Notation and further reading | [References](06-reading.tex) |

To rebuild this tutorial, run `make type-theories` from the [repository root](../).
