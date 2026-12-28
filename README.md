# Tutorials

Each tutorial has its own folder with a PDF to read and the source files to edit.

## Catalog

| Tutorial | Starting point | Materials |
| --- | --- | --- |
| [Type Theories](type-theories/) | Basic set theory and mathematical logic | [Read the PDF](type-theories/type-theories.pdf) · [LaTeX source](type-theories/main.tex) |
| [The Quintic — From Group Theory to the Limits of Radical Formulas](galois-theory/) | School algebra, functions, and sets | [Read the PDF](galois-theory/galois-theory.pdf) · [LaTeX source](galois-theory/main.tex) |
| [Fermat’s Last Theorem — A Guided Proof Sketch](fermats-last-theorem/) | Algebra, prime factorization, and remainders | [Read the PDF](fermats-last-theorem/fermats-last-theorem.pdf) · [LaTeX source](fermats-last-theorem/main.tex) |

## Build the PDFs

With Make and a TeX distribution that includes `latexmk` and pdfLaTeX, run
`make` from the repository root to build every LaTeX tutorial. To build just
one, use its folder name.

```sh
make type-theories
make galois-theory
make fermats-last-theorem
```

Each command updates the PDF in the corresponding folder after a successful
build. Temporary files stay in the tutorial's `.build/` folder.

## Add a tutorial

1. Create a folder with a short name such as `graph-theory/`.
2. Keep the source and figures together in that folder. For LaTeX, use
   `main.tex` as the entry point so Make can find it automatically.
3. Build and review the PDF, then add a row to the catalog and commit the
   source and PDF together.
