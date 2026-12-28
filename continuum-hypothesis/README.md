# The Continuum Hypothesis and the Axiom of Choice

**How Gödel and Cohen proved independence**

[Read the 20-page tutorial](continuum-hypothesis.pdf) · [Open the LaTeX source](main.tex)

Could a set of real numbers be too large to list and too small to pair
off with the whole real line? And if you have infinitely many nonempty
sets, can you always choose one member from each?

Start with sets, functions, and a little logic. The first five lessons
introduce the two questions and explain what it means for an axiom to
be independent. For a short first reading, go from there to the summary
on page 17. For the proof sketches, follow the constructions in order.
The tutorial labels theorems used without proof and includes a worked
solution to each of the 16 exercises.

| Pages | Topic | Source |
| --- | --- | --- |
| 1 | The two questions and a reading guide | [Opening](00-opening.tex) |
| 2–6 | Compare infinities, choose from a family of sets, and define independence. | [Infinite sets](01-infinity.tex) |
| 7–9 | Build Gödel’s constructible universe and locate its reals. | [Constructibility](02-constructibility.tex) |
| 10–14 | Add reals by Cohen forcing and check which cardinals survive. | [Forcing](03-forcing.tex) |
| 15–17 | Find an infinite set with no countably infinite subset and compare the three results. | [Symmetric models](04-symmetry.tex) |
| 18–19 | Check your answers and return to each question. | [Solutions](05-solutions.tex) |
| 20 | Look up notation, original papers, and modern proofs. | [References](06-reading.tex) |

To rebuild the PDF and its TikZ diagrams, run `make continuum-hypothesis`
from the [repository root](../).
