# Detyra 2 – Modeli Semantik i Universitetit (RDF & RDFS)

**Lënda:** Teknologjitë Semantike
**Studenti:** Alban Tahiri

> **Shënim:** Të gjitha të dhënat (universiteti, fakulteti, lëndët, studentët
> dhe profesorët) janë **fiktive** dhe nuk përshkruajnë asnjë institucion apo
> person real.

## Skenari

Një universitet dëshiron të krijojë një **Semantic Knowledge Graph** për të
përfaqësuar informacionin për studentët, profesorët, lëndët dhe fakultetet.
Modeli semantik është dizajnuar me **RDF** dhe **RDFS**.

Hapësirat e emrave (namespaces) të përdorura:

| Prefiksi | URI | Përdorimi |
|----------|-----|-----------|
| `uni:` | `http://example.org/university/ontology#` | Fjalori (klasat dhe properties) |
| `ex:` | `http://example.org/university/data/` | Instancat (të dhënat fiktive të universitetit) |
| `rdf:`, `rdfs:`, `xsd:` | Standardet W3C | Konceptet bazë |

---

## Pjesa 1 – Klasat

U identifikuan **7 klasa**:

| Klasa | Përshkrimi | Nënklasë e |
|-------|------------|------------|
| `uni:Person` | Një person që merr pjesë në jetën universitare | — |
| `uni:Student` | Person që studion në një fakultet dhe regjistrohet në lëndë | `uni:Person` |
| `uni:Professor` | Person që punon në një fakultet dhe jep mësim | `uni:Person` |
| `uni:Organization` | Njësi organizative akademike | — |
| `uni:University` | Institucion i arsimit të lartë, i përbërë nga fakultete | `uni:Organization` |
| `uni:Faculty` | Njësi akademike e universitetit që ofron lëndë | `uni:Organization` |
| `uni:Course` | Lëndë që ofrohet nga një fakultet | — |

### Hierarkia e klasave

```
Person                Organization            Course
 ├── Student           ├── University
 └── Professor         └── Faculty
```

- `Student` dhe `Professor` janë nënklasa të `Person`: çdo student dhe çdo
  profesor është person.
- `University` dhe `Faculty` janë nënklasa të `Organization`.
- `Course` nuk është nënklasë e asnjë klase tjetër.

---

## Pjesa 2 – Properties

U identifikuan **9 properties** (7 object properties dhe 2 datatype properties):

| Property | Domain | Range | Kuptimi |
|----------|--------|-------|---------|
| `uni:memberOf` | `uni:Person` | `uni:Organization` | Personi është anëtar i një organizate |
| `uni:studiesAt` | `uni:Student` | `uni:Faculty` | Studenti studion në fakultet *(subPropertyOf `memberOf`)* |
| `uni:worksAt` | `uni:Professor` | `uni:Faculty` | Profesori punon në fakultet *(subPropertyOf `memberOf`)* |
| `uni:enrolledIn` | `uni:Student` | `uni:Course` | Studenti është i regjistruar në lëndë |
| `uni:teaches` | `uni:Professor` | `uni:Course` | Profesori jep mësim në lëndë |
| `uni:belongsTo` | `uni:Course` | `uni:Faculty` | Lënda i përket fakultetit (që e ofron) |
| `uni:partOf` | `uni:Faculty` | `uni:University` | Fakulteti është pjesë e universitetit |
| `uni:hasName` | `uni:Person` | `xsd:string` | Emri i plotë i personit |
| `uni:hasCredits` | `uni:Course` | `xsd:integer` | Numri i kredive ECTS të lëndës |

**Shënim:** `studiesAt` dhe `worksAt` janë nën-properties të `memberOf`. Nga
`ex:EliraVenhari uni:studiesAt ex:FacultyOfComputing` një reasoner RDFS nxjerr edhe
`ex:EliraVenhari uni:memberOf ex:FacultyOfComputing`.

Properties `teaches`, `enrolledIn`, `belongsTo`, `hasName` dhe `hasCredits`
mbulojnë modelin referent të leksionit L03_RDF (shih detyrën bonus në
`docs/bonus-l03-reference-model.md`).

### Diagrami i modelit

![Modeli RDFS: klasat, hierarkia dhe properties](assets/rdfs-model.svg)

---

## Pjesa 3 – RDF Triples

**34 triples** që përshkruajnë universitetin fiktiv *Aldenmoor University* (subjekt – predikat – objekt):

| # | Subjekti | Predikati | Objekti |
|---|----------|-----------|---------|
| 1 | `ex:AldenmoorUniversity` | `rdf:type` | `uni:University` |
| 2 | `ex:AldenmoorUniversity` | `rdfs:label` | `"Aldenmoor University"@en` |
| 3 | `ex:AldenmoorUniversity` | `rdfs:label` | `"Universiteti Aldenmoor"@sq` |
| 4 | `ex:FacultyOfComputing` | `rdf:type` | `uni:Faculty` |
| 5 | `ex:FacultyOfComputing` | `rdfs:label` | `"Faculty of Computing"@en` |
| 6 | `ex:FacultyOfComputing` | `rdfs:label` | `"Fakulteti i Kompjuterikës"@sq` |
| 7 | `ex:FacultyOfComputing` | `uni:partOf` | `ex:AldenmoorUniversity` |
| 8 | `ex:KnowledgeGraphEngineering` | `rdf:type` | `uni:Course` |
| 9 | `ex:KnowledgeGraphEngineering` | `rdfs:label` | `"Knowledge Graph Engineering"@en` |
| 10 | `ex:KnowledgeGraphEngineering` | `rdfs:label` | `"Inxhinieria e Grafeve të Njohurive"@sq` |
| 11 | `ex:KnowledgeGraphEngineering` | `uni:belongsTo` | `ex:FacultyOfComputing` |
| 12 | `ex:KnowledgeGraphEngineering` | `uni:hasCredits` | `"6"^^xsd:integer` |
| 13 | `ex:DataNetworks` | `rdf:type` | `uni:Course` |
| 14 | `ex:DataNetworks` | `rdfs:label` | `"Data Networks"@en` |
| 15 | `ex:DataNetworks` | `rdfs:label` | `"Rrjetet e të Dhënave"@sq` |
| 16 | `ex:DataNetworks` | `uni:belongsTo` | `ex:FacultyOfComputing` |
| 17 | `ex:DataNetworks` | `uni:hasCredits` | `"5"^^xsd:integer` |
| 18 | `ex:EliraVenhari` | `rdf:type` | `uni:Student` |
| 19 | `ex:EliraVenhari` | `uni:hasName` | `"Elira Venhari"` |
| 20 | `ex:EliraVenhari` | `uni:studiesAt` | `ex:FacultyOfComputing` |
| 21 | `ex:EliraVenhari` | `uni:enrolledIn` | `ex:DataNetworks` |
| 22 | `ex:EliraVenhari` | `uni:enrolledIn` | `ex:KnowledgeGraphEngineering` |
| 23 | `ex:DrenMarlaku` | `rdf:type` | `uni:Student` |
| 24 | `ex:DrenMarlaku` | `uni:hasName` | `"Dren Marlaku"` |
| 25 | `ex:DrenMarlaku` | `uni:studiesAt` | `ex:FacultyOfComputing` |
| 26 | `ex:DrenMarlaku` | `uni:enrolledIn` | `ex:KnowledgeGraphEngineering` |
| 27 | `ex:MirelaKodheli` | `rdf:type` | `uni:Professor` |
| 28 | `ex:MirelaKodheli` | `uni:hasName` | `"Mirela Kodheli"` |
| 29 | `ex:MirelaKodheli` | `uni:worksAt` | `ex:FacultyOfComputing` |
| 30 | `ex:MirelaKodheli` | `uni:teaches` | `ex:KnowledgeGraphEngineering` |
| 31 | `ex:ArianTefta` | `rdf:type` | `uni:Professor` |
| 32 | `ex:ArianTefta` | `uni:hasName` | `"Arian Tefta"` |
| 33 | `ex:ArianTefta` | `uni:worksAt` | `ex:FacultyOfComputing` |
| 34 | `ex:ArianTefta` | `uni:teaches` | `ex:DataNetworks` |

Të njëjtat triples në Turtle gjenden në skedarin `data/university-data.ttl`.

### Çfarë nxjerr një reasoner RDFS

Instancave u është dhënë vetëm klasa më specifike. Nga hierarkia dhe
nën-properties, një reasoner RDFS nxjerr automatikisht:

```turtle
ex:AldenmoorUniversity rdf:type     uni:Organization .
ex:FacultyOfComputing  rdf:type     uni:Organization .
ex:EliraVenhari        rdf:type     uni:Person .
ex:DrenMarlaku         rdf:type     uni:Person .
ex:MirelaKodheli       rdf:type     uni:Person .
ex:ArianTefta          rdf:type     uni:Person .
ex:EliraVenhari        uni:memberOf ex:FacultyOfComputing .
ex:DrenMarlaku         uni:memberOf ex:FacultyOfComputing .
ex:MirelaKodheli       uni:memberOf ex:FacultyOfComputing .
ex:ArianTefta          uni:memberOf ex:FacultyOfComputing .
```

---

## Pjesa 4 – Modeli RDFS (Turtle)

Deklarimet e klasave, hierarkisë dhe properties. Versioni i plotë, me
`rdfs:label` në anglisht dhe shqip dhe `rdfs:comment`, gjendet në skedarin
`ontology/university-schema.ttl`.

```turtle
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix uni:  <http://example.org/university/ontology#> .

# --- Klasat dhe hierarkia ---
uni:Person       a rdfs:Class .
uni:Student      a rdfs:Class ; rdfs:subClassOf uni:Person .
uni:Professor    a rdfs:Class ; rdfs:subClassOf uni:Person .
uni:Organization a rdfs:Class .
uni:University   a rdfs:Class ; rdfs:subClassOf uni:Organization .
uni:Faculty      a rdfs:Class ; rdfs:subClassOf uni:Organization .
uni:Course       a rdfs:Class .

# --- Object properties ---
uni:memberOf   a rdf:Property ;
               rdfs:domain uni:Person ;    rdfs:range uni:Organization .

uni:studiesAt  a rdf:Property ; rdfs:subPropertyOf uni:memberOf ;
               rdfs:domain uni:Student ;   rdfs:range uni:Faculty .

uni:worksAt    a rdf:Property ; rdfs:subPropertyOf uni:memberOf ;
               rdfs:domain uni:Professor ; rdfs:range uni:Faculty .

uni:enrolledIn a rdf:Property ;
               rdfs:domain uni:Student ;   rdfs:range uni:Course .

uni:teaches    a rdf:Property ;
               rdfs:domain uni:Professor ; rdfs:range uni:Course .

uni:belongsTo  a rdf:Property ;
               rdfs:domain uni:Course ;    rdfs:range uni:Faculty .

uni:partOf     a rdf:Property ;
               rdfs:domain uni:Faculty ;   rdfs:range uni:University .

# --- Datatype properties ---
uni:hasName    a rdf:Property ;
               rdfs:domain uni:Person ;    rdfs:range xsd:string .

uni:hasCredits a rdf:Property ;
               rdfs:domain uni:Course ;    rdfs:range xsd:integer .
```

---

## Përmbledhje

| Kërkesa | Minimumi | Realizuar |
|---------|----------|-----------|
| Klasa | 5 | 7 |
| Marrëdhënie nënklase (`rdfs:subClassOf`) | — | 4 |
| Properties me domain dhe range | 5 | 9 |
| RDF triples për universitetin | 10 | 34 |
| Modeli RDFS në Turtle | ✓ | ✓ |
| Bonus: modeli referent L03_RDF (5 klasa, 5 properties) | — | ✓ |
