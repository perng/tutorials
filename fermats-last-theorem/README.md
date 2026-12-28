# Fermat’s Last Theorem

**A guided proof sketch**

[Read the 18-page tutorial](fermats-last-theorem.pdf) · [Open the LaTeX source](main.tex)

We know that $3^2+4^2=5^2$. Why is there no such equation in positive
integers when we replace the squares by cubes, fourth powers, or any
higher power?

The first page gives the whole argument in one picture. Lessons 1–11
explain why a counterexample would produce a semistable elliptic curve
whose modularity forces a nonzero cusp form in a space of dimension zero.
Along the way, the near miss $(-1)^5+2^5=31$ shows exactly where the
argument needs all three numbers to be fifth powers.

Start with school algebra, prime factorization, and remainders. The
tutorial uses the major theorems as stated inputs. The optional lessons
explain the strategy behind modularity lifting and the classical cubic
case. All 14 exercises have worked solutions.

| Pages | Topic | Source |
| --- | --- | --- |
| 1 | The argument in one picture | [Reading guide](00-opening.tex) |
| 2–3 | Reduce the exponents and prove the fourth-power case by descent. | [Exponents](01-exponents.tex) |
| 4–6 | Construct the Frey curve and compute what happens at each prime. | [The Frey curve](02-frey.tex) |
| 7–9 | Match point counts with a modular form and study the Galois action on torsion. | [Modularity](03-modularity.tex) |
| 10–12 | Use Ribet’s theorem and prove why the required form cannot exist. | [The contradiction](04-contradiction.tex) |
| 13–15 | Explore the three–five trick, the role of $R=T$, and descent for cubes. | [Further ideas](05-detours.tex) |
| 16–17 | Check your calculations and return to each question. | [Solutions](06-solutions.tex) |
| 18 | Look up notation and original sources. | [References](07-reading.tex) |

For more on Galois groups, see [The Quintic](../galois-theory/).
To rebuild the PDF and its TikZ diagrams, run `make fermats-last-theorem`
from the [repository root](../).
