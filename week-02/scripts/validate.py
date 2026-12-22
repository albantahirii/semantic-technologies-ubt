#!/usr/bin/env python3
"""Validate the University Semantic Knowledge Graph.

The assignment does not require any software; this script is a quality check
that the Turtle files are correct and consistent with each other:

1. Both files parse as valid Turtle.
2. Schema: every property has exactly one domain and one range, every
   referenced class or property is declared, sub-properties narrow their
   super-property, and every term has an English and an Albanian label.
3. Data: every class and property used is declared in the schema, and every
   triple respects the domain and range of its property.
4. The assignment minimums are met (classes, properties, triples).
5. Bonus: the model contains the reference model from lecture L03_RDF, with
   the expected class hierarchy and the expected domain and range of each
   property.
6. Part 5: every inference explained in the report is derivable by RDFS from
   its declared premise alone, and the Q4 examples are new knowledge (not
   declared in the data).

Inferences are computed with the owlrl RDFS reasoner.

On the domain/range check: RDFS treats rdfs:domain and rdfs:range as
*inference rules*, not constraints. A triple that "violates" a domain is never
an error to an RDFS reasoner; it silently adds a new rdf:type instead. To catch
modelling mistakes, the check therefore uses only the asserted types (closed
under rdfs:subClassOf) and reports any triple that would make a reasoner infer
a type the data did not intend.

Usage:
    python scripts/validate.py [--show-inferences]
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

from owlrl import DeductiveClosure, RDFS_Semantics
from rdflib import RDF, RDFS, XSD, Graph, Literal, Namespace, URIRef
from rdflib.term import Node

WEEK_DIR = Path(__file__).resolve().parent.parent
SCHEMA_FILE = WEEK_DIR / "ontology" / "university-schema.ttl"
DATA_FILE = WEEK_DIR / "data" / "university-data.ttl"

UNI = Namespace("http://example.org/university/ontology#")
DATA = Namespace("http://example.org/university/data/")

# Minimums required by the assignment (Detyra 2).
MIN_CLASSES = 5
MIN_PROPERTIES = 5
MIN_DATA_TRIPLES = 10

# Bonus: reference model from lecture L03_RDF (slide "Classes" / "Property").
# Classes map to their required superclass (None = no superclass required).
# The slide leaves domain and range blank; the values here are this project's
# answer and are documented in docs/bonus-l03-reference-model.md.
REFERENCE_CLASSES: dict[URIRef, URIRef | None] = {
    UNI.Person: None,
    UNI.Student: UNI.Person,
    UNI.Professor: UNI.Person,
    UNI.Course: None,
    UNI.Faculty: None,
}
REFERENCE_PROPERTIES: dict[URIRef, tuple[URIRef, URIRef]] = {
    UNI.teaches: (UNI.Professor, UNI.Course),
    UNI.enrolledIn: (UNI.Student, UNI.Course),
    UNI.belongsTo: (UNI.Course, UNI.Faculty),
    UNI.hasName: (UNI.Person, XSD.string),
    UNI.hasCredits: (UNI.Course, XSD.integer),
}

# Part 5: the inferences answered in docs/report.md. Each entry is
# (question, premise declared in the data, conclusion, conclusion must be new knowledge).
PART5_INFERENCES: tuple[
    tuple[str, tuple[URIRef, URIRef, URIRef], tuple[URIRef, URIRef, URIRef], bool], ...
] = (
    (
        "Q1 class hierarchy",
        (DATA.EliraVenhari, RDF.type, UNI.Student),
        (DATA.EliraVenhari, RDF.type, UNI.Person),
        True,
    ),
    (
        "Q2 domain",
        (DATA.MirelaKodheli, UNI.teaches, DATA.KnowledgeGraphEngineering),
        (DATA.MirelaKodheli, RDF.type, UNI.Professor),
        False,
    ),
    (
        "Q3 range",
        (DATA.EliraVenhari, UNI.enrolledIn, DATA.KnowledgeGraphEngineering),
        (DATA.KnowledgeGraphEngineering, RDF.type, UNI.Course),
        False,
    ),
    (
        "Q4a sub-property",
        (DATA.EliraVenhari, UNI.studiesAt, DATA.FacultyOfComputing),
        (DATA.EliraVenhari, UNI.memberOf, DATA.FacultyOfComputing),
        True,
    ),
    (
        "Q4b sub-property + range",
        (DATA.EliraVenhari, UNI.studiesAt, DATA.FacultyOfComputing),
        (DATA.FacultyOfComputing, RDF.type, UNI.Organization),
        True,
    ),
)

# Built-in predicates that the data may use without declaring them.
BUILT_IN_PREDICATES = {RDF.type, RDFS.label, RDFS.comment}
REQUIRED_LABEL_LANGUAGES = ("en", "sq")


@dataclass
class Report:
    """Collects failed checks so all problems are reported in one run."""

    errors: list[str] = field(default_factory=list)

    def require(self, condition: bool, message: str) -> None:
        if not condition:
            self.errors.append(message)


# --- Loading -----------------------------------------------------------------


def load_turtle(path: Path) -> Graph:
    graph = Graph()
    graph.parse(path, format="turtle")
    return graph


# --- Helpers -----------------------------------------------------------------


def short(graph: Graph, node: Node) -> str:
    """Render a node as a prefixed name (e.g. uni:Student) where possible."""
    return node.n3(graph.namespace_manager)


def declared_classes(schema: Graph) -> set[Node]:
    return set(schema.subjects(RDF.type, RDFS.Class))


def declared_properties(schema: Graph) -> set[Node]:
    return set(schema.subjects(RDF.type, RDF.Property))


def class_and_superclasses(schema: Graph, cls: Node) -> set[Node]:
    """The class itself plus every class above it in the hierarchy."""
    return set(schema.transitive_objects(cls, RDFS.subClassOf))


def asserted_types(schema: Graph, data: Graph, node: Node) -> set[Node]:
    """Asserted rdf:types of a node, closed under rdfs:subClassOf."""
    types: set[Node] = set()
    for cls in data.objects(node, RDF.type):
        types |= class_and_superclasses(schema, cls)
    return types


def is_datatype(node: Node) -> bool:
    return isinstance(node, URIRef) and str(node).startswith(str(XSD))


def literal_datatype(literal: Literal) -> URIRef:
    # In RDF 1.1 a plain literal without a language tag is an xsd:string.
    return literal.datatype or XSD.string


# --- Schema checks -----------------------------------------------------------


def check_schema(schema: Graph, report: Report) -> None:
    classes = declared_classes(schema)
    properties = declared_properties(schema)

    for cls in classes:
        for parent in schema.objects(cls, RDFS.subClassOf):
            report.require(
                parent in classes,
                f"{short(schema, cls)} is a subclass of undeclared class {short(schema, parent)}",
            )

    for prop in properties:
        name = short(schema, prop)
        domains = list(schema.objects(prop, RDFS.domain))
        ranges = list(schema.objects(prop, RDFS.range))

        report.require(len(domains) == 1, f"{name} must have exactly one rdfs:domain")
        report.require(len(ranges) == 1, f"{name} must have exactly one rdfs:range")

        for domain in domains:
            report.require(
                domain in classes,
                f"{name} has undeclared domain {short(schema, domain)}",
            )
        for range_ in ranges:
            report.require(
                range_ in classes or is_datatype(range_),
                f"{name} has undeclared range {short(schema, range_)}",
            )

        for parent in schema.objects(prop, RDFS.subPropertyOf):
            report.require(
                parent in properties,
                f"{name} is a sub-property of undeclared {short(schema, parent)}",
            )
            # A sub-property must not be broader than its super-property.
            for attribute in (RDFS.domain, RDFS.range):
                own = schema.value(prop, attribute)
                inherited = schema.value(parent, attribute)
                report.require(
                    own is not None
                    and inherited is not None
                    and inherited in class_and_superclasses(schema, own),
                    f"{short(schema, attribute)} of {name} must be the same as or "
                    f"narrower than that of {short(schema, parent)}",
                )

    for term in classes | properties:
        languages = {
            label.language
            for label in schema.objects(term, RDFS.label)
            if isinstance(label, Literal)
        }
        for language in REQUIRED_LABEL_LANGUAGES:
            report.require(
                language in languages,
                f"{short(schema, term)} has no rdfs:label in language '{language}'",
            )


# --- Data checks -------------------------------------------------------------


def check_data(schema: Graph, data: Graph, report: Report) -> None:
    classes = declared_classes(schema)
    properties = declared_properties(schema)

    for subject in set(data.subjects()):
        report.require(
            (subject, RDF.type, None) in data,
            f"{short(data, subject)} has no rdf:type",
        )

    for cls in set(data.objects(None, RDF.type)):
        report.require(
            cls in classes,
            f"data uses undeclared class {short(data, cls)}",
        )

    for subject, predicate, obj in data:
        if predicate in BUILT_IN_PREDICATES:
            continue
        triple = f"{short(data, subject)} {short(data, predicate)} {short(data, obj)}"

        if predicate not in properties:
            report.errors.append(f"undeclared property in: {triple}")
            continue

        domain = schema.value(predicate, RDFS.domain)
        range_ = schema.value(predicate, RDFS.range)
        if domain is None or range_ is None:
            continue  # already reported by check_schema

        report.require(
            domain in asserted_types(schema, data, subject),
            f"domain violation ({short(schema, domain)} expected): {triple}",
        )

        if is_datatype(range_):
            report.require(
                isinstance(obj, Literal) and literal_datatype(obj) == range_,
                f"range violation (literal of {short(schema, range_)} expected): {triple}",
            )
        else:
            report.require(
                isinstance(obj, URIRef) and range_ in asserted_types(schema, data, obj),
                f"range violation ({short(schema, range_)} expected): {triple}",
            )


def check_minimums(schema: Graph, data: Graph, report: Report) -> None:
    class_count = len(declared_classes(schema))
    property_count = len(declared_properties(schema))
    hierarchy_count = len(list(schema.triples((None, RDFS.subClassOf, None))))

    report.require(
        class_count >= MIN_CLASSES, f"need >= {MIN_CLASSES} classes, found {class_count}"
    )
    report.require(
        property_count >= MIN_PROPERTIES,
        f"need >= {MIN_PROPERTIES} properties, found {property_count}",
    )
    report.require(hierarchy_count >= 1, "need at least one rdfs:subClassOf statement")
    report.require(
        len(data) >= MIN_DATA_TRIPLES,
        f"need >= {MIN_DATA_TRIPLES} data triples, found {len(data)}",
    )


def check_reference_model(schema: Graph, report: Report) -> None:
    """Bonus: the schema must contain the L03_RDF reference classes and properties."""
    classes = declared_classes(schema)
    properties = declared_properties(schema)

    for cls, parent in REFERENCE_CLASSES.items():
        name = short(schema, cls)
        report.require(cls in classes, f"reference class {name} is not declared")
        if parent is not None:
            report.require(
                (cls, RDFS.subClassOf, parent) in schema,
                f"reference class {name} must be rdfs:subClassOf {short(schema, parent)}",
            )

    for prop, (domain, range_) in REFERENCE_PROPERTIES.items():
        name = short(schema, prop)
        report.require(prop in properties, f"reference property {name} is not declared")
        report.require(
            schema.value(prop, RDFS.domain) == domain,
            f"reference property {name} must have rdfs:domain {short(schema, domain)}",
        )
        report.require(
            schema.value(prop, RDFS.range) == range_,
            f"reference property {name} must have rdfs:range {short(schema, range_)}",
        )


# --- RDFS inference ----------------------------------------------------------


def is_rdf_vocabulary(node: Node) -> bool:
    return isinstance(node, URIRef) and str(node).startswith((str(RDF), str(RDFS)))


def rdfs_inferences(schema: Graph, data: Graph) -> Graph:
    """Return the new triples an RDFS reasoner infers about the data.

    The reasoner is owlrl (`DeductiveClosure(RDFS_Semantics).expand`), which
    materialises the full RDFS closure of schema + data. RDFS semantics also
    adds axiomatic triples about rdf:/rdfs: terms and states that everything is
    an rdfs:Resource; those are filtered out so that only new knowledge about
    our own resources remains.
    """
    closure = Graph()
    for triple in schema:
        closure.add(triple)
    for triple in data:
        closure.add(triple)
    DeductiveClosure(RDFS_Semantics).expand(closure)

    resources = set(data.subjects()) | {
        o for _, p, o in data if p != RDF.type and isinstance(o, URIRef)
    }
    inferred = Graph()
    inferred.namespace_manager = data.namespace_manager
    for triple in closure:
        subject, _, obj = triple
        if triple in schema or triple in data:
            continue
        if subject in resources and not is_rdf_vocabulary(obj):
            inferred.add(triple)
    return inferred


def check_part5_inferences(schema: Graph, data: Graph, report: Report) -> None:
    """Part 5: each answered inference follows from its declared premise alone."""
    for question, premise, conclusion, must_be_new in PART5_INFERENCES:
        report.require(premise in data, f"Part 5 {question}: premise is not declared in the data")

        premise_only = Graph()
        premise_only.add(premise)
        report.require(
            conclusion in rdfs_inferences(schema, premise_only),
            f"Part 5 {question}: conclusion is not derivable from the premise",
        )
        if must_be_new:
            report.require(
                conclusion not in data,
                f"Part 5 {question}: conclusion is already declared, so it is not new knowledge",
            )


# --- Entry point -------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--schema", type=Path, default=SCHEMA_FILE, help="RDFS schema file")
    parser.add_argument("--data", type=Path, default=DATA_FILE, help="instance data file")
    parser.add_argument(
        "--show-inferences",
        action="store_true",
        help="also print the triples an RDFS reasoner would infer from the data",
    )
    args = parser.parse_args()

    report = Report()
    try:
        schema = load_turtle(args.schema)
        data = load_turtle(args.data)
    except Exception as error:  # rdflib raises several parser exception types
        print(f"FAIL  Could not load Turtle: {error}")
        return 1

    check_schema(schema, report)
    check_data(schema, data, report)
    check_minimums(schema, data, report)
    check_reference_model(schema, report)
    check_part5_inferences(schema, data, report)

    print(f"Schema : {args.schema.name} ({len(schema)} triples)")
    print(f"Data   : {args.data.name} ({len(data)} triples)")
    print(
        f"Classes: {len(declared_classes(schema))}   Properties: {len(declared_properties(schema))}"
    )

    if args.show_inferences:
        inferred = rdfs_inferences(schema, data)
        print(f"\nRDFS inferences ({len(inferred)} new triples):")
        for line in sorted(
            f"  {short(data, s)} {short(data, p)} {short(data, o)} ." for s, p, o in inferred
        ):
            print(line)

    if report.errors:
        print(f"\nFAIL  {len(report.errors)} problem(s) found:")
        for error in report.errors:
            print(f"  - {error}")
        return 1

    print("\nPASS  All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
