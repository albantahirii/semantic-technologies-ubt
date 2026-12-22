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

Instancave u është dhënë vetëm klasa më specifike (rregullat shpjegohen në Pjesën 5). Nga hierarkia dhe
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

## Pjesa 5 – Arsyetimi dhe nxjerrja e njohurive (Reasoning & Inference)

**Detyra:** të analizohet modeli RDF/RDFS dhe të përgjigjen pesë pyetjet.

Pyetjet në sllajd përdorin shembuj hipotetikë: një student, një profesor dhe
një lëndë. Këtu ato janë zbatuar mbi të dhënat fiktive të projektit:

| Roli në pyetje | Resursi në të dhënat tona | Pyetjet |
|----------------|---------------------------|---------|
| Studenti | `ex:EliraVenhari` | 1, 3 |
| Profesori | `ex:MirelaKodheli` | 2 |
| Lënda | `ex:KnowledgeGraphEngineering` | 2, 3 |

**Shënimi në shembujt më poshtë:**

- **Deklaruar** = triple që ekziston në skedarët tanë (`ontology/` ose `data/`).
- **Nxjerrë** = triple që nuk e kemi shkruar ne; e shton një reasoner RDFS
  duke zbatuar rregullat standarde të RDFS (W3C, *RDF 1.1 Semantics*).

| Rregulli | Nëse… | …atëherë |
|----------|-------|----------|
| `rdfs9` | `C rdfs:subClassOf D` dhe `x rdf:type C` | `x rdf:type D` |
| `rdfs2` | `p rdfs:domain C` dhe `x p y` | `x rdf:type C` |
| `rdfs3` | `p rdfs:range C` dhe `x p y` | `y rdf:type C` |
| `rdfs7` | `p rdfs:subPropertyOf q` dhe `x p y` | `x q y` |

**Reasoner-i në projekt:** nxjerrjet llogariten me librarinë Python **owlrl**
(`DeductiveClosure(RDFS_Semantics).expand(g)`), e cila materializon në graf
të gjitha triple-at e nxjerra. Semantika RDFS shton edhe shumë triple
aksiomatike për termat `rdf:` dhe `rdfs:` (p.sh. që çdo resurs është
`rdfs:Resource`). Prandaj rezultati filtrohet dhe mbahen vetëm njohuritë e
reja për resurset tona.

### 1. Hierarkia e klasave – çfarë nxjerrim për studentin?

**Deklaruar:**

```turtle
uni:Student      rdfs:subClassOf  uni:Person .      # ontology/university-schema.ttl
ex:EliraVenhari  rdf:type         uni:Student .     # data/university-data.ttl
```

**Nxjerrë** (rregulli `rdfs9`):

```turtle
ex:EliraVenhari  rdf:type  uni:Person .
```

**Pse:** `rdfs:subClassOf` do të thotë se çdo instancë e nënklasës është edhe
instancë e superklasës (bashkësia e studentëve është nënbashkësi e bashkësisë
së personave). Meqë Elira është `uni:Student`, ajo është domosdoshmërisht edhe
`uni:Person`. Prandaj për të vlen gjithçka që modeli thotë për personat, p.sh.
mund të ketë `uni:hasName`.

Ky triple **nuk** është i deklaruar në të dhëna, pra është njohuri e re. Në të
njëjtën mënyrë nxirret `uni:Person` edhe për `ex:DrenMarlaku`, dhe përmes
`uni:Professor rdfs:subClassOf uni:Person` edhe për të dy profesorët.

### 2. Domain – çfarë nxjerrim për profesoreshën?

**Deklaruar:**

```turtle
uni:teaches       rdfs:domain  uni:Professor .                    # ontologjia
ex:MirelaKodheli  uni:teaches  ex:KnowledgeGraphEngineering .     # të dhënat
```

**Nxjerrë** (rregulli `rdfs2`):

```turtle
ex:MirelaKodheli  rdf:type  uni:Professor .
```

**Pse:** `rdfs:domain` thotë se **subjekti** i çdo triple-i me `uni:teaches`
është `uni:Professor`. Meqë Mirela jep mësim në një lëndë, reasoner-i
përfundon se ajo është profesoreshë. Pastaj, me `rdfs9`, ajo është edhe
`uni:Person`.

Në të dhënat tona Mirela është deklaruar edhe drejtpërdrejt si
`uni:Professor`. Reasoner-i e nxjerr të njëjtin përfundim në mënyrë të pavarur,
gjë që konfirmon se të dhënat janë konsistente me modelin. Edhe pa këtë
deklarim, `rdfs2` do ta nxirrte vetëm nga triple-i `uni:teaches`. Kjo është
verifikuar në `scripts/validate.py`.

**Kujdes:** në RDFS, domain-i është **rregull nxjerrjeje, jo kufizim**. Nëse
gabimisht shkruajmë që një student "teaches", RDFS nuk jep gabim, por nxjerr
që studenti është edhe profesor. Prandaj validatori ynë i kontrollon tipat e
deklaruar.

### 3. Range – çfarë nxjerrim për lëndën?

**Deklaruar:**

```turtle
uni:enrolledIn   rdfs:range      uni:Course .                     # ontologjia
ex:EliraVenhari  uni:enrolledIn  ex:KnowledgeGraphEngineering .   # të dhënat
```

**Nxjerrë** (rregulli `rdfs3`):

```turtle
ex:KnowledgeGraphEngineering  rdf:type  uni:Course .
```

**Pse:** `rdfs:range` thotë se **objekti** i çdo triple-i me `uni:enrolledIn`
është `uni:Course`. Meqë Elira është e regjistruar në *Knowledge Graph
Engineering*, kjo duhet të jetë lëndë.

Edhe këtu lënda është deklaruar drejtpërdrejt si `uni:Course` në të dhëna.
Reasoner-i e konfirmon këtë, dhe do ta nxirrte edhe pa deklarimin, vetëm nga
triple-i `uni:enrolledIn`.

### 4. Dy shembuj shtesë të njohurive të nxjerra

Të dy përfundimet më poshtë **nuk** janë të deklaruara askund në
`data/university-data.ttl`. Ato rrjedhin vetëm nga modeli RDFS.

**Shembulli 4a – nën-property (`rdfs7`)**

**Deklaruar:**

```turtle
uni:studiesAt    rdfs:subPropertyOf  uni:memberOf .            # ontologjia
ex:EliraVenhari  uni:studiesAt       ex:FacultyOfComputing .   # të dhënat
```

**Nxjerrë:**

```turtle
ex:EliraVenhari  uni:memberOf  ex:FacultyOfComputing .
```

`uni:studiesAt` është një formë më specifike e `uni:memberOf`: kush studion në
një fakultet është anëtar i tij. Të dhënat nuk përmbajnë asnjë triple me
`uni:memberOf`, por reasoner-i e nxjerr për të katër personat (dy studentët me
`studiesAt`, dy profesorët me `worksAt`). Kështu një pyetje e vetme si "kush
janë anëtarët e fakultetit?" i gjen të gjithë, pa e shkruar këtë lidhje dy herë.

**Shembulli 4b – zinxhir nxjerrjesh: nën-property + range (`rdfs7` → `rdfs3`)**

**Deklaruar:**

```turtle
uni:worksAt   rdfs:subPropertyOf  uni:memberOf .              # ontologjia
uni:memberOf  rdfs:range          uni:Organization .          # ontologjia
ex:ArianTefta uni:worksAt         ex:FacultyOfComputing .     # të dhënat
```

**Nxjerrë**, në dy hapa:

```turtle
ex:ArianTefta          uni:memberOf  ex:FacultyOfComputing .   # hapi 1: rdfs7
ex:FacultyOfComputing  rdf:type      uni:Organization .        # hapi 2: rdfs3 mbi hapin 1
```

Në të dhëna fakulteti është deklaruar vetëm si `uni:Faculty`. Reasoner-i nxjerr
që ai është edhe `uni:Organization` duke kombinuar dy rregulla: përfundimi i
hapit të parë bëhet premisë e hapit të dytë. I njëjti përfundim del edhe nga
`uni:Faculty rdfs:subClassOf uni:Organization` (`rdfs9`). Kur dy rrugë të
pavarura arrijnë te i njëjti përfundim, modeli është koherent.

### Përmbledhje: të deklaruara kundrejt të nxjerrave

| # | Premisa e deklaruar (të dhënat) | Rregulli | Triple i nxjerrë | I ri? |
|---|---------------------------------|----------|------------------|-------|
| 1 | `ex:EliraVenhari rdf:type uni:Student` | `rdfs9` | `ex:EliraVenhari rdf:type uni:Person` | Po |
| 2 | `ex:MirelaKodheli uni:teaches ex:KnowledgeGraphEngineering` | `rdfs2` | `ex:MirelaKodheli rdf:type uni:Professor` | Jo, konfirmon deklarimin |
| 3 | `ex:EliraVenhari uni:enrolledIn ex:KnowledgeGraphEngineering` | `rdfs3` | `ex:KnowledgeGraphEngineering rdf:type uni:Course` | Jo, konfirmon deklarimin |
| 4a | `ex:EliraVenhari uni:studiesAt ex:FacultyOfComputing` | `rdfs7` | `ex:EliraVenhari uni:memberOf ex:FacultyOfComputing` | Po |
| 4b | `ex:ArianTefta uni:worksAt ex:FacultyOfComputing` | `rdfs7` → `rdfs3` | `ex:FacultyOfComputing rdf:type uni:Organization` | Po |

Çdo rresht verifikohet automatikisht nga `scripts/validate.py` me reasoner-in
owlrl: përfundimi nxirret vetëm nga premisa e tij dhe skema, dhe përfundimet "Po" nuk ekzistojnë
në të dhëna. Lista e plotë e 10 triple-ave që nxjerr reasoner-i është në
Pjesën 3.

### 5. RDF kundrejt RDFS

| | **RDF** | **RDFS** |
|---|---------|----------|
| Çfarë është | Modeli i të dhënave: çdo fakt është një triple *subjekt – predikat – objekt* | Fjalor (vocabulary) mbi RDF për të përshkruar vetë strukturën e të dhënave |
| Çfarë përshkruan | Fakte për resurse konkrete (instanca) | Klasat, hierarkitë dhe properties: "skema" e të dhënave |
| Elementet kryesore | `rdf:type`, `rdf:Property`, IRI, literale | `rdfs:Class`, `rdfs:subClassOf`, `rdfs:subPropertyOf`, `rdfs:domain`, `rdfs:range`, `rdfs:label`, `rdfs:comment` |
| Kuptimi (semantika) | Grafi thotë vetëm atë që është shkruar | Ka rregulla nxjerrjeje: nga faktet e deklaruara rrjedhin fakte të reja |
| Në projektin tonë | `data/university-data.ttl` (34 triple) | `ontology/university-schema.ttl` (7 klasa, 9 properties) |

Me pak fjalë: **RDF tregon *çfarë* dimë, RDFS tregon *si është organizuar* ajo
që dimë.**

**Pse RDFS është i rëndësishëm për njohuritë e strukturuara:**

1. **Kuptim i përbashkët.** Klasat dhe properties marrin përkufizim të qartë
   (domain, range, etiketa). Kushdo që i përdor të dhënat e kupton njësoj se
   çfarë do të thotë `uni:teaches`.
2. **Hierarki dhe ripërdorim.** Me `rdfs:subClassOf` dhe `rdfs:subPropertyOf`,
   ajo që vlen për `uni:Person` vlen automatikisht për studentët dhe
   profesorët. Ajo që vlen për `uni:memberOf` vlen për `studiesAt` dhe
   `worksAt`.
3. **Njohuri të reja pa përsëritje.** Nga 34 triple të deklaruara, reasoner-i
   nxjerr edhe 10 të tjera (Pjesa 3). Nuk na duhet të shkruajmë
   `ex:EliraVenhari rdf:type uni:Person` apo lidhjet `uni:memberOf`. Të dhënat
   mbeten të shkurtra dhe pa mospërputhje.
4. **Pyetje më të fuqishme.** Një kërkim për të gjithë `uni:Person` kthen
   studentët dhe profesorët, edhe pse asnjëri nuk është deklaruar si `Person`.
5. **Integrim.** Burime të ndryshme të dhënash që përdorin të njëjtin fjalor
   RDFS mund të bashkohen dhe të interpretohen në të njëjtën mënyrë.
6. **Bazë për OWL.** RDFS është shtresa mbi të cilën ndërtohet OWL.

**Kufizimi:** RDFS nuk *validon* të dhënat. Domain-i dhe range-i shtojnë fakte,
nuk ndalojnë gabime, dhe nuk ka kardinalitet apo klasa disjunkte. Për këto
nevojiten OWL ose SHACL. Në këtë projekt, kontrolli i gabimeve bëhet nga
`scripts/validate.py`.

---

## Përmbledhje

| Kërkesa | Minimumi | Realizuar |
|---------|----------|-----------|
| Klasa | 5 | 7 |
| Marrëdhënie nënklase (`rdfs:subClassOf`) | — | 4 |
| Properties me domain dhe range | 5 | 9 |
| RDF triples për universitetin | 10 | 34 |
| Modeli RDFS në Turtle | ✓ | ✓ |
| Pjesa 5: arsyetimi dhe nxjerrja e njohurive (5 pyetje) | — | ✓ |
| Bonus: modeli referent L03_RDF (5 klasa, 5 properties) | — | ✓ |
