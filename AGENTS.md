# Publishing tutorials

Publish each new tutorial at https://ai.perng.com/tutorials/ alongside the
existing collection. Keep the LaTeX source and reviewed PDF together in
`<slug>/`, with the PDF named `<slug>.pdf`. Update the README catalog.
Use the PDF title and subject or supply a short entry in `site/catalog.json`.

The web host checks the public main branch every ten minutes, copies the
PDFs and rebuilds the HTML index. After publishing, verify the new link
and the PDF against the committed file. The ai-perng-com-sync skill can
also deploy a fresh staging directory created by `python3 site/build.py`.
Never sync the source checkout as the public folder.
