# Tutorials

Read the [tutorials on ai.perng.com](https://ai.perng.com/tutorials/).
Each tutorial has its own folder with a PDF to read and the source files to edit.

## Catalog

| Tutorial | Starting point | Materials |
| --- | --- | --- |
| [Type Theories](type-theories/) | Basic set theory and mathematical logic | [Read the PDF](type-theories/type-theories.pdf) · [LaTeX source](type-theories/main.tex) |
| [The Quintic — From Group Theory to the Limits of Radical Formulas](galois-theory/) | School algebra, functions, and sets | [Read the PDF](galois-theory/galois-theory.pdf) · [LaTeX source](galois-theory/main.tex) |
| [Fermat’s Last Theorem — A Guided Proof Sketch](fermats-last-theorem/) | Algebra, prime factorization, and remainders | [Read the PDF](fermats-last-theorem/fermats-last-theorem.pdf) · [LaTeX source](fermats-last-theorem/main.tex) |
| [The Continuum Hypothesis and the Axiom of Choice](continuum-hypothesis/) | Sets, functions, and elementary logic | [Read the PDF](continuum-hypothesis/continuum-hypothesis.pdf) · [LaTeX source](continuum-hypothesis/main.tex) |

## Build the PDFs

With Make and a TeX distribution that includes `latexmk` and pdfLaTeX, run
`make` from the repository root to build every LaTeX tutorial. To build just
one, use its folder name.

```sh
make type-theories
make galois-theory
make fermats-last-theorem
make continuum-hypothesis
```

Each command updates the PDF in the corresponding folder after a successful
build. Temporary files stay in the tutorial's `.build/` folder.

## Add a tutorial

1. Create a folder with a short name such as `graph-theory/`.
2. Keep the source and figures together in that folder. For LaTeX, use
   `main.tex` as the entry point so Make can find it automatically.
3. Build and review the PDF. Name it after the folder, for example
   `graph-theory/graph-theory.pdf`. Use lowercase letters, digits, and
   hyphens in folder names.
4. Add a row to the catalog and commit the source and PDF together.
   Pushing the PDF to `main` publishes it automatically.

## Publishing

The host checks public `main` every ten minutes. It copies new and changed
tutorial PDFs and writes the [HTML index](https://ai.perng.com/tutorials/)
last. A tutorial with no entry in [site/catalog.json](site/catalog.json)
uses the PDF title and subject. Add an optional title, description, and
lesson count there for a shorter listing. Page counts come from the PDFs.

To preview the site, run `python3 site/build.py .build/preview` with Python
3.10 or newer and Poppler's `pdfinfo` installed. Use an empty destination.
The output includes a local `site.txt` for manual syncs. Leave that control
file out of the public directory.

The scheduled publisher runs a private copy of `site/refresh.py`,
`site/build.py`, and `site/index.template.html` on the host. It reads only
catalog data and matching PDFs from GitHub. Changes to the publisher or
its template require a separate host update. No server credentials are
needed in GitHub. Existing files are never deleted by a refresh.
