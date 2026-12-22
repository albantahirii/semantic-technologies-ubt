# Repository Conventions

These rules keep every weekly assignment consistent, self-contained and easy to
extend. New weeks follow them without exception.

## 1. Repository layout

```
semantic-technologies-ubt/
├── README.md                 # Course overview and week index
├── docs/                     # Repository-wide documentation (this file, course map)
├── week-NN/                  # One self-contained folder per week
├── requirements.txt          # Runtime dependencies shared by all weeks
├── requirements-dev.txt      # Development tools (linter)
├── pyproject.toml            # Shared code-style configuration
├── .editorconfig             # Shared editor formatting rules
└── .vscode/                  # Shared VS Code tasks, debug configs and settings
```

There is **one** Python environment (`.venv/` at the root) for the whole
repository. Weeks never ship their own `requirements.txt`; a new dependency is
added to the root file.

## 2. Week folders

**Naming:** `week-NN`, where `NN` is the two-digit week number, e.g. `week-02`.
The folder name stays short; the week's topic goes in the title of its `README.md`
and in the week index of the root `README.md`.

**Layout:** every week uses the same sub-folders. Create only the ones the week
needs.

| Path | Purpose | Required |
|------|---------|----------|
| `README.md` | Objective, concepts, implementation, how to run, results (English) | Yes |
| `data/` | RDF instance data (`.ttl`) | If the week has data |
| `ontology/` | RDFS/OWL vocabulary (`.ttl`) | If the week defines a schema |
| `queries/` | SPARQL queries (`.rq`) | If the week uses SPARQL |
| `scripts/` | Python tools (parsing, validation, conversion) | If the week has code |
| `output/` | Generated files that are part of the deliverable | If any |
| `docs/report.md` | The academic write-up as submitted (Albanian) | Yes |
| `docs/assets/` | Diagrams used by the week's documentation | If any |

A week must be understandable on its own: its `README.md` explains everything
needed to read, run and verify it.

## 3. Documentation language

- Repository documentation (`README.md` files, this file, design notes): **English**.
- Academic write-ups (`docs/report.md`): **Albanian**, as required by the course.

## 4. RDF / Turtle

- Turtle (`.ttl`) is the source format; other serialisations are generated.
- Every file starts with a header comment stating the week, the assignment and
  what the file contains, then the `@prefix` block.
- Own vocabularies and resources use `http://example.org/...` namespaces, never
  a real domain.
- Schema (TBox) and instance data (ABox) live in separate files
  (`ontology/` and `data/`).
- Vocabulary terms carry an `rdfs:label` in English (`@en`) and Albanian (`@sq`)
  and an `rdfs:comment`.
- Instances are typed with their most specific class; superclasses follow from
  `rdfs:subClassOf`.
- Statements about one subject are grouped with `;` and `,`; predicates are
  aligned in a column.

## 5. Data policy

Datasets about a university must use **fictional** entities only: no real
students, professors, courses, faculties or institutions. Fictional entities
must still be realistic and semantically consistent, and each dataset states in
its header comment that its data is fictional.

## 6. Python

- Python 3.9+, dependencies from the root `requirements.txt`.
- Scripts are run from the repository root but work from any directory: paths
  are resolved from the script location
  (`WEEK_DIR = Path(__file__).resolve().parent.parent`).
- Each script has a module docstring with usage, a `main()` entry point and the
  `if __name__ == "__main__":` guard. Validation scripts exit with `0` on
  success and `1` on failure.
- Code style is enforced with Ruff using the root `pyproject.toml`:

  ```bash
  ruff check . && ruff format --check .
  ```

## 7. Diagrams

All diagrams share one blueprint-style identity and are stored as **SVG** in
`docs/assets/` (repository level) or `week-NN/docs/assets/` (week level).
SVG is versionable, scales cleanly and renders on GitHub and in VS Code.

| Element | Specification |
|---------|---------------|
| Background | `#0d2c54` with a 20 px minor / 100 px major grid at low opacity |
| Linework and text | `#eaf2ff` (structure), `#6fd0ff` (relations, accents), `#a9c1e0` (literals, secondary text) |
| Font | Monospace (`JetBrains Mono`, `SF Mono`, `Menlo`, `Consolas`) |
| Sheet | Double frame, zone markers, heading `WEEK NN · TOPIC` with a subtitle |
| Notation | Solid arrow = object property · hollow triangle = `rdfs:subClassOf` · dashed arrow and box = datatype property and literal |
| Extras | A legend and a title block naming the source file |

Diagrams are static and functional: each one explains structure that would be
harder to follow in text. No decorative images.

## 8. Adding a new week

1. Create `week-NN/` with the layout from section 2.
2. Write the week's `README.md` (objective, concepts, files, how to run, results)
   and `docs/report.md`.
3. Add any new dependency to the root `requirements.txt`.
4. Add a VS Code task (and, for scripts, a debug configuration) to `.vscode/`.
5. Add the week to the index table in the root `README.md` and to
   `docs/assets/course-map.svg`.
6. Run the checks (`ruff`, the week's scripts) before committing.

## 9. Git workflow

Commits and pushes are made manually. One logical change per commit, with a
short imperative message (e.g. `Add week 03 SPARQL queries`). Generated files in
`output/` are committed only when they are part of the deliverable.
