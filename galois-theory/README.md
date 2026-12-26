# The Quintic

**From group theory to the limits of radical formulas**

[Read the 26-page tutorial](galois-theory.pdf) · [Open the LaTeX source](main.tex)

Why can we write down all the roots of $x^5-2=0$, while even one root of
$x^5-4x+2=0$ is beyond arithmetic and nested radicals over the rationals?
Start by rotating a paper triangle. The same six permutations reappear
when we study the roots of a cubic.

The 21 lessons assume familiar algebra, functions, and basic set notation.
They introduce groups and fields from scratch. We use the facts that a
complex polynomial of positive degree splits into linear factors and that a
real polynomial changing sign on an interval has a zero there.

| Pages | What you will learn | Source |
| --- | --- | --- |
| 2–8 | Compute with permutations and prove why the groups on four and five labels behave differently. | [Groups and permutations](01-symmetries.tex) |
| 9–13 | Find which permutations preserve the arithmetic relations among the roots. | [Fields and roots](02-fields.tex) |
| 14–17 | Prove both directions of Galois’s criterion for solvability by radicals. | [Galois’s criterion](03-radicals.tex) |
| 18–22 | Find the full group of a specific quintic and prove the Abel–Ruffini theorem for degree five. | [The quintic](04-quintic.tex) |
| 23–25 | Check the 21 exercises, each with a link back to its lesson. | [Worked solutions](05-solutions.tex) |
| 26 | Look up the notation or follow the sources, including Galois’s memoir. | [References](06-reading.tex) |

For a first reading focused on the impossibility proof, go from Lesson 14
to Lesson 17. Lessons 15 and 16 prove the converse and explain why
radical formulas exist through degree four.

To rebuild the PDF, run `make galois-theory` from the [repository root](../).
All the figures are drawn in LaTeX with TikZ.
