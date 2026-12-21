# ProgLang Knowledge Graph - Semantic Technologies

RDF knowledge graph in Turtle modelling programming languages, their creators and
institutions, parsed and serialised with rdflib. Semantic Technologies course, L2 RDF (UBT).

**Lënda:** Semantic Technologies, L2 RDF (UBT, Computer Science and Engineering)
**Studenti:** Alban Tahiri

## Tema

Grafi modelon tri gjuhë programimi (C, Python, Java), personat që i krijuan dhe
institucionet ku u krijuan. Lidhja `ex:influencedBy` tregon që Python dhe Java
janë ndikuar nga C.

| Lloji | Burimet |
|---|---|
| `schema:ComputerLanguage` | `ex:c_language`, `ex:python`, `ex:java` |
| `foaf:Person` | `ex:dennis_ritchie`, `ex:guido_van_rossum`, `ex:james_gosling` |
| `schema:Organization` | `ex:bell_labs`, `ex:cwi`, `ex:sun_microsystems` |

## Diagrami i grafit

![ProgLang Knowledge Graph](graph-diagram.png)

## Kërkesat e detyrës

| Kërkesa | Si plotësohet |
|---|---|
| Prefikset `ex:`, `foaf:`, `xsd:`, `schema:` | Të deklaruara në krye të `mydata.ttl` |
| Të paktën 4 burime | 9 burime |
| 15+ triple | 43 triple |
| Typed literal | `"1991"^^xsd:gYear`, `"1956-01-31"^^xsd:date` |
| Language tag | `"Python"@en`, përshkrime me `@en` dhe `@sq`, emri i CWI me `@nl` |
| Lidhje mes burimeve | `ex:designedBy`, `ex:influencedBy`, `schema:affiliation` |

## Ekzekutimi

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Kontrolli nga slide-i
python -c "import rdflib; g=rdflib.Graph().parse('mydata.ttl'); print(len(g))"
# -> 43

# Parsimi + serializimi në JSON-LD dhe RDF/XML
python rdf_tools.py
```

Rezultati:

```
Triples:    43
Resources:  9
Predicates: 11
Saved json-ld  -> output/mydata.jsonld
Saved xml      -> output/mydata.rdf
```

## Krahasimi i formateve

| Formati | Madhësia | Rreshta | Vërejtje |
|---|---|---|---|
| Turtle (`mydata.ttl`) | 3.2 KB | 74 | Më i lexueshmi për njeriun: prefikse, `;` dhe `,` për të shkurtuar tripletat |
| RDF/XML (`mydata.rdf`) | 4.4 KB | 69 | Strukturë XML; typed literal dhe language tag dalin si atribute `rdf:datatype` dhe `xml:lang` |
| JSON-LD (`mydata.jsonld`) | 5.4 KB | 240 | Më i gjati, sepse çdo vlerë shkruhet si objekt (`@value`, `@type`, `@language`); i përshtatshëm për web dhe API |

Të tre formatet përmbajnë **të njëjtat 43 triple**: ndryshon vetëm sintaksa, jo grafi.

## Skedarët

```
proglang-knowledge-graph/
├── mydata.ttl          # grafi RDF (deliverable)
├── rdf_tools.py        # parsimi dhe serializimi me rdflib
├── output/
│   ├── mydata.jsonld   # serializimi JSON-LD
│   └── mydata.rdf      # serializimi RDF/XML
├── graph-diagram.png   # diagrami i grafit
├── graph-sketch.jpg    # skica e vizatuar me dorë (deliverable)
├── requirements.txt
└── README.md
```
