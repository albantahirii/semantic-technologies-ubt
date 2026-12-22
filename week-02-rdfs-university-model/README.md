# Week 02 — RDFS: A University Semantic Model

**Assignment:** Detyra 2 (Parts 1–5) — design a university knowledge graph with RDF
and RDFS and reason over it, plus the bonus task (the reference model from lecture L03_RDF)
**Report (Albanian):** [`docs/report.md`](docs/report.md) ·
**Bonus (Albanian):** [`docs/bonus-l03-reference-model.md`](docs/bonus-l03-reference-model.md) ·
**Design notes:** [`docs/design-notes.md`](docs/design-notes.md)

## Objective

Week 01 described individual resources. This week adds the **schema layer**:
an RDFS vocabulary that defines the classes, the class hierarchy and the
properties (with domain and range) of a university. A dataset is then written
against that vocabulary, and Part 5 shows what an RDFS reasoner can infer from it.

| Part | Requirement | Delivered |
|------|-------------|-----------|
| 1 – Classes | ≥ 5 classes and their subclass relations | 7 classes, 4 `rdfs:subClassOf` |
| 2 – Properties | ≥ 5 properties with domain and range | 9 properties, 2 `rdfs:subPropertyOf` |
| 3 – Triples | ≥ 10 RDF triples about a university | 34 triples |
| 4 – RDFS model | Classes, hierarchy and properties in Turtle | `ontology/university-schema.ttl` |
| 5 – Reasoning | Inference via subclass, domain, range + 2 more examples; RDF vs RDFS | Report Part 5; every inference verified |
| Bonus – L03_RDF | Reference classes and properties with domain and range | Integrated and validated |

All instance data is **fictional**: *Aldenmoor University* and its faculty,
courses, students and professors are invented.

## The model

![Week 02 RDFS model](docs/assets/rdfs-model.svg)

| Class | Subclass of |
|-------|-------------|
| `uni:Person` | – |
| `uni:Student`, `uni:Professor` | `uni:Person` |
| `uni:Organization` | – |
| `uni:University`, `uni:Faculty` | `uni:Organization` |
| `uni:Course` | – |

| Property | Domain | Range | Kind |
|----------|--------|-------|------|
| `uni:memberOf` | `uni:Person` | `uni:Organization` | object |
| `uni:studiesAt` ⊑ `memberOf` | `uni:Student` | `uni:Faculty` | object |
| `uni:worksAt` ⊑ `memberOf` | `uni:Professor` | `uni:Faculty` | object |
| `uni:enrolledIn` ★ | `uni:Student` | `uni:Course` | object |
| `uni:teaches` ★ | `uni:Professor` | `uni:Course` | object |
| `uni:belongsTo` ★ | `uni:Course` | `uni:Faculty` | object |
| `uni:partOf` | `uni:Faculty` | `uni:University` | object |
| `uni:hasName` ★ | `uni:Person` | `xsd:string` | datatype |
| `uni:hasCredits` ★ | `uni:Course` | `xsd:integer` | datatype |

★ = property from the L03_RDF reference model (bonus).

**Fictional dataset (`data/university-data.ttl`):** one university, one
faculty, two courses (6 and 5 ECTS), two students and two professors. Every
specific class and property is used directly. The general terms (`uni:Person`,
`uni:Organization`, `uni:memberOf`) are reached through RDFS inference.

## Files

```
week-02-rdfs-university-model/
├── ontology/
│   └── university-schema.ttl         # Part 4 – RDFS vocabulary (TBox)
├── data/
│   └── university-data.ttl           # Part 3 – fictional instance data (ABox)
├── scripts/
│   └── validate.py                   # Consistency and requirement checks
└── docs/
    ├── report.md                     # Parts 1–5 write-up (Albanian)
    ├── bonus-l03-reference-model.md  # Bonus write-up (Albanian)
    ├── design-notes.md               # Requirements analysis and design decisions
    └── assets/rdfs-model.svg
```

## How to run

From the repository root, with the shared environment set up (see the
[root README](../README.md#getting-started)):

```bash
python week-02-rdfs-university-model/scripts/validate.py                    # all checks
python week-02-rdfs-university-model/scripts/validate.py --show-inferences  # plus RDFS inferences
```

In VS Code: **Run Task → Week 02 · Validate RDFS model**.

### What the validator checks

Inferences are computed with the **owlrl** RDFS reasoner
(`DeductiveClosure(RDFS_Semantics).expand(g)`). RDFS also adds many axiomatic
triples about `rdf:`/`rdfs:` terms, so the result is filtered to new knowledge
about our own resources.


- Both Turtle files parse.
- Every property has exactly one `rdfs:domain` and one `rdfs:range`; every
  referenced class is declared; sub-properties are not broader than their
  super-property; every term has `@en` and `@sq` labels.
- Every class and property used in the data is declared, and every triple
  respects its property's domain and range. RDFS treats domain and range as
  inference rules, not constraints, so this check uses the asserted types to
  catch mistakes a reasoner would silently turn into wrong inferences.
- Assignment minimums: ≥ 5 classes, ≥ 5 properties, ≥ 1 subclass relation,
  ≥ 10 triples.
- Bonus: the L03_RDF classes, hierarchy, domains and ranges are present.
- Part 5: each inference answered in the report follows from its declared
  premise alone, and the two additional examples (Q4) are not already declared.

## Results

```
Schema : university-schema.ttl (88 triples)
Data   : university-data.ttl (34 triples)
Classes: 7   Properties: 9

RDFS inferences (10 new triples):
  ex:AldenmoorUniversity rdf:type uni:Organization .
  ex:EliraVenhari rdf:type uni:Person .
  ex:EliraVenhari uni:memberOf ex:FacultyOfComputing .
  ...

PASS  All checks passed.
```

An RDFS reasoner adds exactly what the model intends and nothing else (Part 5
of the report explains each rule). It
infers `uni:Person` for every student and professor, `uni:Organization` for the
university and the faculty, and `uni:memberOf` from `studiesAt` / `worksAt`.
