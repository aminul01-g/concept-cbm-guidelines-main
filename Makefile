# Concept-CBM Guidelines — submission preparation targets.
# The pinned Cycle-2 venv is expected at /tmp/opencode/venv-c2 (see requirements-cycle2.txt);
# override PYTHON to use any interpreter with the pinned packages installed.

PYTHON ?= /tmp/opencode/venv-c2/bin/python

.PHONY: test supp manuscript validate clean

test:
	$(PYTHON) -m pytest tests/test_cycle2.py tests/test_cycle2_units.py -v

supp:
	$(PYTHON) submission/build_supplementary.py
	cd submission/supplementary && pdflatex -interaction=nonstopmode supplementary_material.tex >/dev/null && pdflatex -interaction=nonstopmode supplementary_material.tex >/dev/null

manuscript:
	cd submission/manuscript && pdflatex -interaction=nonstopmode main.tex >/dev/null && bibtex main >/dev/null && pdflatex -interaction=nonstopmode main.tex >/dev/null && pdflatex -interaction=nonstopmode main.tex >/dev/null

validate:
	VALIDATE_RUN_TESTS=1 $(PYTHON) submission/validate_submission.py

clean:
	rm -f submission/manuscript/*.aux submission/manuscript/*.log submission/manuscript/*.out \
		submission/manuscript/*.blg submission/manuscript/*.spl \
		submission/supplementary/*.aux submission/supplementary/*.log submission/supplementary/*.out
