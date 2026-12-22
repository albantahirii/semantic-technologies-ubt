# Week 01 — RDF: A First Knowledge Graph (Programming Languages)

**Lecture:** L2 RDF — *Hands-on: your first RDF graph*
**Report (Albanian):** [`docs/report.md`](docs/report.md)

## Objective

Build a first RDF graph in Turtle using shared vocabularies, typed literals and
language tags. Then parse it with rdflib and serialise it to other RDF formats
to see that the syntax changes but the graph stays the same.

## What the graph models

Three programming languages, the people who designed them, and the
organisations they worked at. `ex:influencedBy` records that Python and Java
were influenced by C. These are public historical facts, not personal or
institutional data.

![Week 01 RDF graph](docs/assets/graph-diagram.svg)

| Type | Resources |
|------|-----------|
| `schema:ComputerLanguage` | `ex:c_language`, `ex:python`, `ex:java` |
| `foaf:Person` | `ex:dennis_ritchie`, `ex:guido_van_rossum`, `ex:james_gosling` |
| `schema:Organization` | `ex:bell_labs`, `ex:cwi`, `ex:sun_microsystems` |

## Concepts demonstrated

| Concept | Where |
|---------|-------|
| Prefixes and shared vocabularies (`ex:`, `foaf:`, `schema:`, `xsd:`) | Prefix block of `data/mydata.ttl` |
| Resources linked by object properties | `ex:designedBy`, `ex:influencedBy`, `schema:affiliation` |
| Typed literals | `"1991"^^xsd:gYear`, `"1956-01-31"^^xsd:date` |
| Language-tagged literals | `"Python"@en`, descriptions in `@en` and `@sq`, CWI's name in `@nl` |
| Serialisation formats | `output/mydata.jsonld` (JSON-LD), `output/mydata.rdf` (RDF/XML) |

## Files

```
week-01-rdf-programming-languages/
├── data/
│   └── mydata.ttl            # The RDF graph (deliverable)
├── scripts/
│   └── rdf_tools.py          # Parse, summarise and serialise with rdflib
├── output/
│   ├── mydata.jsonld         # JSON-LD serialisation
│   └── mydata.rdf            # RDF/XML serialisation
└── docs/
    ├── report.md             # Assignment write-up (Albanian)
    └── assets/graph-diagram.svg
```

## How to run

From the repository root, with the shared environment set up (see the
[root README](../README.md#getting-started)):

```bash
# Quick check from the lecture slide: number of triples
python -c "import rdflib; print(len(rdflib.Graph().parse('week-01-rdf-programming-languages/data/mydata.ttl')))"
# -> 43

# Parse, summarise, and write JSON-LD + RDF/XML to output/
python week-01-rdf-programming-languages/scripts/rdf_tools.py
```

In VS Code: **Run Task → Week 01 · Parse and serialise RDF**.

## Results

```
Triples:    43
Resources:  9
Predicates: 11
Saved json-ld  -> output/mydata.jsonld
Saved xml      -> output/mydata.rdf
```

All three formats contain the same 43 triples. Turtle is the most readable,
RDF/XML expresses datatypes and language tags as XML attributes, and JSON-LD is
the most verbose but the most convenient for web APIs. The full comparison is
in the report.

> Re-running `rdf_tools.py` with a different rdflib version may write the
> triples in a different order. The graph is identical; only the file layout
> changes.
