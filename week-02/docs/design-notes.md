# Design Notes — Requirements, Decisions and Roadmap

## 1. The task

**Course:** Semantic Technologies
**Assignment:** Detyra 2

A university wants a **Semantic Knowledge Graph** of its students, professors,
courses and faculties. The task is to **design the semantic model using RDF and
RDFS**. No software implementation is required.

## 2. Requirements

| # | Part | Requirement | Minimum |
|---|------|-------------|---------|
| R1 | Part 1 – Classes | Identify classes for the university system | ≥ 5 classes |
| R2 | Part 1 – Hierarchy | State which classes are subclasses of others | ≥ 1 `rdfs:subClassOf` |
| R3 | Part 2 – Properties | Identify properties, each with a domain and a range | ≥ 5 properties |
| R4 | Part 3 – Triples | RDF triples describing a university (fictional data only) | ≥ 10 triples |
| R5 | Part 4 – RDFS model | Declare classes, hierarchy and properties in **Turtle** | — |
| R6 | Part 5 – Reasoning | Answer the five inference questions (subclass, domain, range, two further examples, RDF vs RDFS) using our own model | 5 answers |
| R7 | Bonus – L03_RDF | Cover the lecture's reference model: classes Person, Student, Professor, Course, Faculty and properties teaches, enrolledIn, belongsTo, hasName, hasCredits, with domain and range filled in | 5 classes, 5 properties |
| R8 | Documentation | Every visual is functional and uses one blueprint-style identity | — |

### Constraints derived from the task

- **RDF + RDFS only.** No OWL constructs (`owl:Class`, `owl:ObjectProperty`,
  cardinality, etc.). Classes are `rdfs:Class`; properties are `rdf:Property`.
- **Turtle syntax** for the model.
- The triples describe a university. **All instance data is fictional** (project
  requirement): no real institution, course, student or professor appears anywhere.

## 3. Analysis and design decisions

| Decision | Reason |
|----------|--------|
| Separate schema (`ontology/`) and data (`data/`) | Standard TBox / ABox separation. Part 4 asks for the model; Part 3 for instance triples. The vocabulary can be reused with other data. |
| `Organization` superclass of `University` and `Faculty` | Gives the hierarchy two branches and a natural range for `memberOf`. |
| `memberOf` with sub-properties `studiesAt` and `worksAt` | Shows the RDFS property hierarchy (`rdfs:subPropertyOf`) next to the class hierarchy. A reasoner infers `memberOf` from either. |
| One domain and one range per property | In RDFS, several domains mean the *intersection*, which is a common modelling error. One each keeps the meaning clear. |
| Instances typed with the most specific class only | `uni:Person` etc. follow from `rdfs:subClassOf`; repeating them would be redundant. |
| `http://example.org/...` namespaces | The model must not claim a real domain it does not control. `example.org` is reserved for this purpose. |
| Labels in English (`@en`) and Albanian (`@sq`) | Matches the bilingual course and demonstrates RDF language tags. |
| Datatype properties `hasName` (`xsd:string`) and `hasCredits` (`xsd:integer`) | Show literal-valued properties alongside the object properties. |
| Bonus integrated, not bolted on | The L03_RDF names replace our synonyms (`offeredBy` → `belongsTo`, `fullName` → `hasName`) so the model has one property per meaning; `hasCredits` is added. Details in `bonus-l03-reference-model.md`. |
| owlrl as the RDFS reasoner | The library recommended in lecture L03 (`DeductiveClosure(RDFS_Semantics)`). It replaces a hand-written rule loop, so the project relies on a standard, tested implementation. Axiomatic `rdf:`/`rdfs:` triples are filtered out. |
| One diagram, as SVG (`docs/assets/rdfs-model.svg`) | Vector, versionable, renders on GitHub and in VS Code. One blueprint style for the whole project instead of default Mermaid styling. |

### RDFS semantics to keep in mind

`rdfs:domain` and `rdfs:range` are **inference rules, not constraints**. If
`ex:X uni:teaches ex:Y`, an RDFS reasoner concludes that `ex:X` is a
`uni:Professor` — it never reports an error. The validator in `scripts/`
therefore checks the data against the *asserted* types, so a modelling mistake
shows up as an error instead of a silent, wrong inference.

## 4. Roadmap

| Step | Deliverable | Status |
|------|-------------|--------|
| 1 | Requirements analysis and design decisions (this document) | Done |
| 2 | Classes and hierarchy — Part 1 | Done |
| 3 | Properties with domain and range — Part 2 | Done |
| 4 | RDFS schema in Turtle — Part 4 (`ontology/university-schema.ttl`) | Done |
| 5 | Instance triples about a fictional university — Part 3 (`data/university-data.ttl`) | Done |
| 6 | Submission document — Parts 1–4 (`docs/report.md`) | Done |
| 7 | Validation: syntax, consistency, domain/range, minimums | Done |
| 8 | Bonus: L03_RDF reference model integrated and validated (`docs/bonus-l03-reference-model.md`) | Done |
| 9 | Model diagram (`docs/assets/rdfs-model.svg`) | Done |
| 10 | Part 5 – reasoning answers in the report, each inference verified by `scripts/validate.py` | Done |
| 11 | owlrl RDFS reasoner used for all inferences | Done |

Possible extensions (outside the scope of Detyra 2): more courses and students,
SPARQL queries over the graph, or an OWL version with cardinality constraints.
