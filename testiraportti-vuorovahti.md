# Vuorovahti – selaintestauksen raportti

**Testattu:** 30.11.2026  
**Selain:** Chromium (headless)  
**Automaatiotyökalu:** Playwright for Python  
**Tulos:** 12/12 testiä läpäisi

## Testit

1. Sivu latautuu ja kuusi vuoroa näkyy.
2. Aiemmin kohteessa käynyt työntekijä ehdotetaan ensisijaisena.
3. Päällekkäisiä työntekijöitä ei ehdoteta vapaina.
4. Vahvistus aktivoituu vasta työntekijän valinnan jälkeen.
5. Korvaajan osoittaminen päivittää vuoron ja tilannekuvan.
6. Ei-vapaita-tilanteessa näytetään lähialueen työntekijät.
7. Lähialueen työntekijöitä ei voi valita automaattisesti.
8. Päällekkäisyys tarkistetaan uudelleen vahvistushetkellä.
9. Alkutilanteen palautus palauttaa myös simuloidun poissaolon.
10. Mobiilinäkymässä ei synny vaakasuuntaista ylivuotoa 390 px leveydellä.
11. Uusi selainistunto käynnistyy demon alkutilanteessa.
12. Selainkonsolissa ei ole virheitä.

## Huomio testauksen rajoista

Testit kattavat tämän staattisen demoversion keskeiset selainkäyttöpolut. Ne eivät ole tuotantotason kuormitus-, tietoturva-, saavutettavuus- tai eri selainten yhteensopivuustestejä. Testidatan "ei vapaita työntekijöitä" -tilanne käynnistetään demon omalla simulointipainikkeella.

## Testien suorittaminen

Asenna Pythonin Playwright-paketti ja varmista, että Chromium on käytettävissä. Muuta testitiedoston HTML-polku tarvittaessa ja suorita:

```bash
python test_vuorovahti.py
```
