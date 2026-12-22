# Semantic Technologies — Weekly Assignments

Hands-on assignments for the **Semantic Technologies** course, one folder per
week. Each week builds on the previous one, from the RDF data model to RDFS
schemas and beyond.

**Student:** Alban Tahiri

![Course map](docs/assets/course-map.svg)

## Weeks

| Week | Topic | Assignment | Key concepts | Status |
|------|-------|------------|--------------|--------|
| [01](week-01-rdf-programming-languages/) | RDF — a first knowledge graph | L2 RDF hands-on | Triples, prefixes, typed and language-tagged literals, Turtle → JSON-LD / RDF/XML | Done |
| [02](week-02-rdfs-university-model/) | RDFS — a university semantic model | Detyra 2 (Parts 1–5) + L03_RDF bonus | Classes, `subClassOf`, domain/range, `subPropertyOf`, TBox vs ABox, inference | Done |

Each week folder has its own `README.md` (objective, implementation, how to run,
results) and a `docs/report.md` with the academic write-up in Albanian.

## Repository structure

```
semantic-technologies-ubt/
├── README.md
├── docs/
│   ├── conventions.md                 # Layout, naming, Turtle/Python style, data policy
│   └── assets/course-map.svg
├── week-01-rdf-programming-languages/
│   ├── README.md
│   ├── data/          scripts/          output/          docs/
├── week-02-rdfs-university-model/
│   ├── README.md
│   ├── ontology/      data/             scripts/         docs/
├── requirements.txt                   # Runtime dependencies (rdflib, owlrl)
├── requirements-dev.txt               # + development tools (ruff)
├── pyproject.toml                     # Shared code style
├── .editorconfig
└── .vscode/                           # Shared tasks, debug configs, settings
```

All weeks share one Python environment, one code style and one VS Code
configuration. The rules every week follows are in
[`docs/conventions.md`](docs/conventions.md).

## Getting started

Requires Python 3.9+.

```bash
git clone https://github.com/albantahirii/semantic-technologies-ubt.git
cd semantic-technologies-ubt

python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt  # rdflib, owlrl + ruff
```

## Running the weeks

All commands run from the repository root.

| Week | Command | What it does |
|------|---------|--------------|
| 01 | `python week-01-rdf-programming-languages/scripts/rdf_tools.py` | Parses the graph, prints a summary, writes JSON-LD and RDF/XML |
| 02 | `python week-02-rdfs-university-model/scripts/validate.py` | Validates the RDFS model and data against all requirements |
| 02 | `python week-02-rdfs-university-model/scripts/validate.py --show-inferences` | Also lists the triples an RDFS reasoner infers |
| all | `ruff check . && ruff format --check .` | Checks code style |

### In VS Code

Open the repository folder and accept the recommended extensions (Turtle
language support, Python, EditorConfig). Then use **Terminal → Run Task…**:

| Task | Purpose |
|------|---------|
| Setup · Create virtual environment | Creates `.venv` and installs `requirements-dev.txt` (run once) |
| Week 01 · Parse and serialise RDF | Runs Week 01 |
| Week 02 · Validate RDFS model | Runs Week 02's checks (also with inferences) |
| Check · All weeks | Lint + Week 02 validation (default build task, <kbd>⇧⌘B</kbd>) |

Each week's script can also be debugged from **Run and Debug**.

## Data policy

University datasets use **fictional** entities only: no real students,
professors, courses, faculties or institutions (see
[conventions](docs/conventions.md#5-data-policy)). Week 01 describes public
historical facts about programming languages and their designers.

## Technologies

RDF 1.1 · RDFS · Turtle · JSON-LD · RDF/XML · Python 3 ·
[rdflib](https://rdflib.readthedocs.io/) · [owlrl](https://owl-rl.readthedocs.io/) (RDFS reasoner) ·
[Ruff](https://docs.astral.sh/ruff/)
