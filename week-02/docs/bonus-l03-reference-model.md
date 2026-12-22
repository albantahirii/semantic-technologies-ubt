# Detyrë Bonus – Modeli referent nga leksioni L03_RDF

## 1. Kërkesa

Në sllajdin e leksionit **L03_RDF** jepet një tabelë me klasat dhe
properties e sistemit universitar. Kolonat **Domain** dhe **Range** janë lënë
bosh, për t'u plotësuar.

### Klasat në sllajd

| Klasa | Nënklasë e |
|-------|------------|
| Person | – |
| Student | Person |
| Professor | Person |
| Course | – |
| Faculty | – |

### Properties në sllajd

| Property | Domain | Range |
|----------|--------|-------|
| teaches | ? | ? |
| enrolledIn | ? | ? |
| belongsTo | ? | ? |
| hasName | ? | ? |
| hasCredits | ? | ? |

## 2. Zgjidhja

Modeli referent nuk është shtuar si shembull i veçantë: është **integruar në
modelin ekzistues** (`ontology/university-schema.ttl`), me të njëjtin
namespace `uni:` dhe të njëjtat rregulla dizajni.

### Klasat

Të 5 klasat dhe të dy marrëdhëniet e nënklasës ekzistonin tashmë në model:

| Klasa | Nënklasë e (sllajdi) | Në modelin tonë |
|-------|----------------------|-----------------|
| `uni:Person` | – | – |
| `uni:Student` | `uni:Person` | `uni:Person` ✓ |
| `uni:Professor` | `uni:Person` | `uni:Person` ✓ |
| `uni:Course` | – | – |
| `uni:Faculty` | – | `uni:Organization` *(zgjerim)* |

**Zgjerimi:** modeli ynë shton klasat `uni:Organization` dhe
`uni:University`, sepse modeli përshkruan edhe vetë universitetin (`uni:partOf`).
`Faculty` dhe `University` janë nënklasa të `Organization`. Kjo nuk bie ndesh
me sllajdin: `Faculty` mbetet klasë më vete, vetëm se tani ka edhe një
superklasë.

### Properties – plotësimi i Domain dhe Range

| Property | Domain | Range | Arsyetimi |
|----------|--------|-------|-----------|
| `uni:teaches` | `uni:Professor` | `uni:Course` | Profesori jep mësim në një lëndë |
| `uni:enrolledIn` | `uni:Student` | `uni:Course` | Studenti regjistrohet në një lëndë |
| `uni:belongsTo` | `uni:Course` | `uni:Faculty` | Lënda i përket fakultetit që e ofron |
| `uni:hasName` | `uni:Person` | `xsd:string` | Emri është vlerë tekstuale (literal) |
| `uni:hasCredits` | `uni:Course` | `xsd:integer` | Kreditë ECTS janë numër i plotë |

- `teaches`, `enrolledIn` dhe `belongsTo` janë **object properties**: lidhin
  dy resurse.
- `hasName` dhe `hasCredits` janë **datatype properties**: lidhin një resurs
  me një vlerë literale (`xsd:string`, `xsd:integer`).
- Në RDF+RDFS të gjitha deklarohen si `rdf:Property`; dallimi mes tyre
  shprehet nga `rdfs:range` (klasë ose datatype XSD).

### Si u integrua në modelin ekzistues

| Ndryshimi | Arsyeja |
|-----------|---------|
| `offeredBy` → **`belongsTo`** | E njëjta marrëdhënie (Course → Faculty). U përdor emri i leksionit në vend që të kemi dy properties me të njëjtin kuptim. |
| `fullName` → **`hasName`** | E njëjta marrëdhënie (Person → xsd:string). U përdor emri i leksionit. |
| **`hasCredits`** u shtua | Property e re, Course → xsd:integer. |
| `teaches`, `enrolledIn` | Ekzistonin tashmë me domain dhe range të njëjtë. |

Turtle (pjesë nga `ontology/university-schema.ttl`):

```turtle
uni:teaches
    a               rdf:Property ;
    rdfs:domain     uni:Professor ;
    rdfs:range      uni:Course .

uni:enrolledIn
    a               rdf:Property ;
    rdfs:domain     uni:Student ;
    rdfs:range      uni:Course .

uni:belongsTo
    a               rdf:Property ;
    rdfs:domain     uni:Course ;
    rdfs:range      uni:Faculty .

uni:hasName
    a               rdf:Property ;
    rdfs:domain     uni:Person ;
    rdfs:range      xsd:string .

uni:hasCredits
    a               rdf:Property ;
    rdfs:domain     uni:Course ;
    rdfs:range      xsd:integer .
```

Shembull përdorimi në të dhënat fiktive (`data/university-data.ttl`):

```turtle
ex:KnowledgeGraphEngineering  uni:belongsTo  ex:FacultyOfComputing .
ex:KnowledgeGraphEngineering  uni:hasCredits 6 .
ex:EliraVenhari               uni:hasName    "Elira Venhari" .
```

## 3. Validimi

`scripts/validate.py` e kontrollon modelin referent automatikisht
(`check_reference_model`):

- të 5 klasat e sllajdit janë të deklaruara;
- `Student` dhe `Professor` janë `rdfs:subClassOf uni:Person`;
- secila nga 5 properties është e deklaruar, me domain dhe range si në tabelën
  më sipër.

Kontrollet e përgjithshme vlejnë edhe për properties e reja: p.sh. një
`uni:hasCredits "six"` ose `uni:hasCredits` mbi një student raportohen si
gabime range dhe domain.
