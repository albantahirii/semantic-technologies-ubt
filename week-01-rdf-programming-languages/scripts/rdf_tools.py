"""Parse data/mydata.ttl with rdflib, print a short summary and serialise it
as JSON-LD and RDF/XML into output/.

Usage (from any directory):
    python week-01-rdf-programming-languages/scripts/rdf_tools.py
"""

from pathlib import Path

from rdflib import Graph

WEEK_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = WEEK_DIR / "data" / "mydata.ttl"
OUTPUT_DIR = WEEK_DIR / "output"

FORMATS = {
    "json-ld": "mydata.jsonld",
    "xml": "mydata.rdf",
}


def load_graph(path: Path) -> Graph:
    graph = Graph()
    graph.parse(path, format="turtle")
    # rdflib binds "schema" to https://schema.org/ by default; keep our http:// prefix name
    graph.bind("schema", "http://schema.org/", override=True, replace=True)
    return graph


def print_summary(graph: Graph) -> None:
    subjects = set(graph.subjects())
    predicates = set(graph.predicates())
    print(f"Triples:    {len(graph)}")
    print(f"Resources:  {len(subjects)}")
    print(f"Predicates: {len(predicates)}")


def serialise(graph: Graph, output_dir: Path) -> None:
    output_dir.mkdir(exist_ok=True)
    for rdf_format, filename in FORMATS.items():
        target = output_dir / filename
        graph.serialize(destination=target, format=rdf_format)
        print(f"Saved {rdf_format:<8} -> {target.relative_to(WEEK_DIR)}")


def main() -> None:
    graph = load_graph(INPUT_FILE)
    print_summary(graph)
    serialise(graph, OUTPUT_DIR)


if __name__ == "__main__":
    main()
