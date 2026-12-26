TUTORIALS := $(patsubst %/main.tex,%,$(wildcard */main.tex))

.PHONY: all $(TUTORIALS)
all: $(TUTORIALS)

$(TUTORIALS):
	cd "$@" && latexmk -pdf -halt-on-error -file-line-error -interaction=nonstopmode -outdir=.build main.tex
	cp "$@/.build/main.pdf" "$@/$@.pdf"
