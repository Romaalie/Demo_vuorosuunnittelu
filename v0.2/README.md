# Vuorovahti – kotisiivouksen vuorojen hallinnan minidemo

Vuorovahti on selaimessa toimiva minidemo kotitalouksille siivouspalveluita tarjoavan yrityksen työnjohdon tueksi. Demo havainnollistaa, miten työnjohto voi reagoida äkilliseen poissaoloon ja löytää avoimeen asiakaskäyntiin sopivan korvaajan.

Kaikki nimet, asiakkaat, osoitteet, postinumerot, työvuorot, sijainnit ja reititystiedot ovat kuvitteellisia. Demossa ei ole yhteyksiä oikeisiin yrityksiin, asiakkaisiin tai työntekijöihin.

## Ratkaistava ongelma

Pääongelma on **äkillisen työntekijän poissaolon aiheuttaman kotisiivousvuoron uudelleenjärjestely**. Työnjohtajan pitää löytää korvaaja niin, että asiakaskäynti ei jää hoitamatta eikä työntekijälle synny päällekkäisiä työvuoroja.

Korvaajan etsiminen etenee kahdessa vaiheessa:

1. Järjestelmä etsii työntekijät, joilla ei ole päällekkäistä työvuoroa. Jos joku heistä on aiemmin käynyt samassa kotitaloudessa, hänet nostetaan ehdotuksissa ensisijaiseksi.
2. Jos vapaita työntekijöitä ei löydy, järjestelmä näyttää postinumeroalueiden demojärjestyksen perusteella lähialueen työntekijöitä työnjohdon manuaalista selvitystä varten. Näitä työntekijöitä ei voi valita automaattisesti korvaajaksi.

## Demon sisältö ja käytettävissä olevat toiminnot

- Päivän kuuden kuvitteellisen kotisiivouskäynnin aikataulunäkymä.
- Työntekijöiden demotiedot ja päivän saatavuuden yleiskuva.
- Valmiiksi simuloitu poissaolo, joka avaa yhden asiakaskäynnin korvaajalle.
- Korvaajaehdotukset, joissa aiempi kohdetuntemus priorisoidaan vapaiden työntekijöiden joukossa.
- Työvuorojen päällekkäisyyden tarkistus sekä ehdokasta valittaessa että osoitusta vahvistettaessa.
- Erillinen testitila, jossa vapaita työntekijöitä ei ole. Se näyttää lähialueen työntekijöitä manuaalista jatkoselvitystä varten.
- Reitin havainnollistus: työnjohtaja voi valita reittinäkymään työntekijän ja tarkastella kuvitteellista lähtöaluetta, korvauskohdetta, seuraavaa asiakaskohdetta, arvioituja ajoaikoja, etäisyyksiä ja aikataulumarginaalia.
- Demon palautus alkutilanteeseen.
- Responsiivinen käyttöliittymä, jota voi kokeilla myös kapealla näytöllä.

## Reitin havainnollistuksen rajaus

Karttanäkymä on **kaaviomainen ja kuvitteellinen visualisointi**, ei oikea kartta. Sen tarkoitus on näyttää käyttäjälle reititystoiminnon idea ja havainnollistaa, millaisia tietoja työnjohto voisi käyttää päätöksenteossa.

Reittien koordinaatit, viivat, etäisyydet ja ajoajat ovat staattista demodataa. Ne eivät perustu todelliseen maantieteeseen, osoitteiden geokoodaukseen, liikennetilanteeseen tai reititysmoottorin laskentaan. Kartta ei ole mittakaavassa.

## Käytettävissä olevat teknologiat

- HTML käyttöliittymän rakenteeseen
- CSS ulkoasuun ja responsiivisuuteen
- Vanilla JavaScript tilanhallintaan, ehdokaslogiikkaan ja SVG-reittikuvan piirtämiseen
- SVG kaaviomaisen reitin visualisointiin
- Playwright ja Chromium selainautomaatiotesteihin

Demo ei tarvitse backend-palvelinta, tietokantaa, API-avaimia eikä ulkoisia JavaScript-kirjastoja. HTML-tiedoston voi avata suoraan selaimessa.

## Näin kokeilet demoa

1. Avaa `siivousvuorot-demo.html` selaimessa.
2. Poissaolo ja avoin vuoro ovat valmiina demossa.
3. Valitse poikkeaman kohdasta **Etsi korvaaja**.
4. Tarkastele vapaita ehdokkaita. Emma on ensisijainen, koska hän tuntee kyseisen kotitalouden.
5. Valitse ehdokas. Reittinäkymän työntekijä vaihtuu samalla valituksi työntekijäksi.
6. Voit tarkastella myös muita reittejä reittikartan pudotusvalikosta.
7. Kokeile korvaajanäkymän painiketta **Testaa tilanne: ei vapaita työntekijöitä** nähdäksesi manuaalisen selvityksen vaihtoehdot.
8. Palauta demo alkutilanteeseen sivun alareunan painikkeesta.

## Rajaukset: mitä demo ei tee

Seuraavat toiminnot eivät ole käytettävissä tässä minidemossa. Ne on rajattu pois, koska tehtävän tavoitteena on toteuttaa yksi selkeä työnkulku ja sen poikkeustilanteen käsittely rajatussa ajassa ilman oikeita henkilötietoja tai ulkoisia yritysyhteyksiä.

- **Oikea kartta, geokoodaus ja reittilaskenta:** demo ei kutsu Google Maps-, HERE-, Mapbox- tai muuta reititys-API:a. Tämän vuoksi sijainnit ja matka-ajat ovat vain havainnollistavia.
- **Todellinen etäisyyteen perustuva lähimmän työntekijän haku:** lähialueen järjestys perustuu käsin määriteltyyn postinumerotaulukkoon, ei koordinaatteihin tai ajoaikoihin.
- **Työntekijöiden reaaliaikainen sijainti:** järjestelmä ei seuraa työntekijöitä eikä käytä GPS-tietoja.
- **Asiakas- tai työntekijärekisteri:** tiedot ovat kovakoodattua demodataa, eikä sovelluksessa voi lisätä tai muokata oikeita asiakas- tai työntekijätietoja.
- **Tietojen pysyvä tallennus ja käyttäjätunnukset:** muutokset säilyvät vain avoinna olevan sivun muistissa. Sivun uudelleenlataus palauttaa demodatan.
- **Ilmoitusten lähetys:** työntekijöille tai asiakkaille ei lähetetä tekstiviestejä, sähköposteja tai push-ilmoituksia.
- **Työvuorojen automaattinen uudelleenjärjestely:** järjestelmä ei siirrä muiden työntekijöiden vuoroja eikä muuta asiakkaiden sovittuja aikoja. Mahdollinen uudelleenjärjestely jää työnjohdon arvioitavaksi.
- **Työehtojen ja osaamisen tarkistus:** demo ei tarkista työaikalainsäädäntöä, lepoaikoja, taukoja, työehtosopimuksia, työntekijän osaamista, avainten hallintaa tai asiakkaan erityistoiveita.
- **Tuotantokäytön tietoturva ja käyttöoikeudet:** sovelluksessa ei ole kirjautumista, roolipohjaisia oikeuksia, auditointilokia eikä henkilötietojen hallintaa.

## Testaus

Selainkäyttöä testataan Playwrightilla oikeassa Chromium-selaimessa. Testit kattavat:

- sivun latautumisen ja demovuorot
- kartan renderöitymisen sekä reittitietojen näyttämisen
- työntekijän valinnan ja reittinäkymän päivittymisen
- tutun työntekijän priorisoinnin
- päällekkäisten työvuorojen poissulkemisen ja vahvistushetken uudelleentarkistuksen
- korvaajan osoittamisen ja tilannekuvan päivittymisen
- tilanteen, jossa vapaita työntekijöitä ei löydy
- mobiilinäkymän vaakasuuntaisen ylivuodon
- uuden selainistunnon alkutilan sekä selainkonsolin virheet

Testien ajaminen paikallisesti:

```bash
python -m pip install playwright
python -m playwright install chromium
python test_vuorovahti.py
```

Testit on ajettu tässä toimitusversiossa Chromiumilla: **17/17 testiä läpäisi**. Testaus ei kuitenkaan vastaa kattavaa tuotantotason laadunvarmistusta. Se ei sisällä esimerkiksi tietoturva-, kuormitus-, saavutettavuus- tai eri selainten yhteensopivuustestausta.

## Mahdollisia jatkokehitysideoita

1. **Oikea reitityspalvelu:** liitetään backendin kautta Google Routes API, HERE tai Mapbox. Palvelulla voidaan laskea ajoajat ja etäisyydet useille ehdokkaille yhdellä matriisikyselyllä.
2. **Aikataulun toteutettavuuden tarkistus:** huomioidaan työvuorojen lisäksi siirtymät, tauot, työaikarajat, kohteen arvioitu kesto ja seuraavan asiakaskäynnin alkamisaika.
3. **Parempi ehdokkaiden pisteytys:** yhdistetään kohdetuntemus, todellinen ajoaika, asiakkaan toiveet, työntekijän osaaminen ja työkuorman tasaisuus. Pakolliset aikataulu- ja kelpoisuusehdot tarkistetaan ennen pisteytystä.
4. **Vuorojen uudelleenjärjestelyn ehdotukset:** etsitään turvallisia vaihtoehtoja, kuten käyntien järjestyksen vaihtaminen tai asiakkaan kanssa sovittava ajanmuutos. Muutokset vaativat työnjohdon hyväksynnän.
5. **Backend ja tietokanta:** tallennetaan asiakkaat, kohteet, työntekijät, vuorot ja muutosten historia palvelinpuolelle.
6. **Ilmoitukset ja kuittaukset:** lisätään työntekijän korvaajapyynnön hyväksyntä sekä asiakkaan informointi sovituilla kanavilla.
7. **Käyttöoikeudet ja tietosuoja:** toteutetaan kirjautuminen, roolit, auditointiloki, tietojen minimointi ja määritellyt säilytysajat.
8. **Laajempi laadunvarmistus:** lisätään yksikkö- ja integraatiotestit, saavutettavuustestaus sekä testit eri selaimille ja näytöille.

## Tiedostot

- `siivousvuorot-demo.html` – selainkäyttöinen demo
- `test_vuorovahti.py` – Playwright-selaintestit
- `README.md` – tämä kuvaus ja käyttöohje
