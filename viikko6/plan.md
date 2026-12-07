# Kokemuskertomus

Ensimmäinen suunnitelma ehdotti kyselyiden jäsentämistä `QueryBuilder`issa, nykyisten matchereiden uudelleenkäyttöä sekä ehtojen ja operaattorien etusijan testaamista. Suunnitelmaan lisättiin erillinen vaihe virheellisille kyselyille: puuttuville arvoille, tuntemattomille operaattoreille ja virheellisille numeroille sekä sen varmistamiselle, ettei epäonnistunut jäsennys muuta builderia.

Toteutus eteni suunnitelman mukaisesti: ensin kirjoitettiin testit, sitten toteutettiin ehtojen jäsennys ja operaattorien etusija, ja lopuksi virhe- ja ketjutustestit. Koodi on melko helposti seurattavaa, koska parserin metodit erottelevat `or`-ryhmät, `and`-ryhmät ja yksittäiset ehdot, ja matcher-luokat vastaavat arvioinnista. Työssä opin erityisesti, miten kieliopin jakaminen etusijatasoihin saa `and`-operaattorin sitomaan `or`-operaattoria vahvemmin.
