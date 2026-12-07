# Kyselykieli

Ohjelma tukee yksinkertaisia pelaajakyselyitä, jotka jäsennetään olemassa oleviksi matchereiksi ja suoritetaan pelaaja-aineistoa vasten.

## Kielioppi

Kysely koostuu yhdestä tai useammasta ehdosta, jotka yhdistetään pienaakkosin kirjoitetuilla `and`- ja `or`-operaattoreilla:

```text
team = <team>
<attribute> >= <integer>
<attribute> < <integer>
```

Esimerkkejä:

```text
team = NYR and goals >= 10 and goals < 20
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

Välilyönnit operaattorien ympärillä ovat valinnaisia. Joukkueen nimi on yksi token; lainattuja arvoja tai välilyöntejä sisältäviä joukkueen nimiä ei tueta. Numeeriset arvot ovat epänegatiivisia kokonaislukuja. Pelaajan numeerisia attribuutteja ovat esimerkiksi `goals`, `assists` ja `points`; `team` käyttää omaa yhtäsuuruusehtoaan.

## Operaattorien etusija

`and` sitoo vahvemmin kuin `or`. Siksi:

```text
A or B and C
```

tulkitaan näin:

```text
A or (B and C)
```

Sulkeita ei tueta.

## Parseri ja builder

`QueryBuilder().parse(query).build()` jäsentää kyselyn ja lisää sen matcher-puun builderiin. `parse` palauttaa builderin, joten jäsennettyä kyselyä voi ketjuttaa nykyisiin fluent-metodeihin.

Rekursiivinen parseri käsittelee `or`-lausekkeen `and`-ryhmien joukkona ja jäsentää sen jälkeen yksittäiset ehdot. Se muuntaa ehdot olemassa oleviksi `PlaysIn`-, `HasAtLeast`- ja `HasFewerThan`-matchereiksi ja yhdistää ne `And`- ja `Or`-matchereilla. Matcherien toimintaa ei toteuteta uudelleen. Koko kysely jäsennetään ennen kuin tulos lisätään builderiin.

`build()` palauttaa `All`-olion, jos builderissa ei ole matchereita; muuten se palauttaa builderin matcherit sisältävän `And`-olion. Nykyiset builder-metodit, kuten `plays_in`, `has_at_least`, `has_fewer_than` ja `one_of`, ovat edelleen käytettävissä.

```mermaid
flowchart TD
    A[QueryBuilder.parse kysely] --> B[_QueryParser tokenisoi syotteen]
    B --> C[parse]
    C --> D[_parse_or]
    D --> E[_parse_and]
    E --> F[_parse_condition]
    F --> G{Condition form}
    G -->|team = arvo| H[PlaysIn]
    G -->|attribuutti >= kokonaisluku| I[HasAtLeast]
    G -->|attribuutti < kokonaisluku| J[HasFewerThan]
    H --> K[And / Or matcher-puu]
    I --> K
    J --> K
    K --> L[Lisataan matcher onnistuneen jäsennyksen jälkeen]
    L --> M[QueryBuilder.build]
```

## Virheelliset kyselyt

Virheellinen syntaksi nostaa `ValueError`-poikkeuksen. Tällaisia tapauksia ovat tyhjä kysely, keskeneräinen ehto, tukematon vertailuoperaattori, virheellinen numeroarvo ja odottamaton token. Epäonnistunut jäsennys ei lisää osittaista matcheria builderiin.

Attribuuttien nimiä ei tarkisteta jäsennyksen aikana. Syntaktisesti kelvollinen numeerinen ehto attribuutille, jota pelaajalla ei ole, voi nostaa `AttributeError`-poikkeuksen matcher-arvioinnissa.
