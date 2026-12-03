from playwright.sync_api import sync_playwright
from pathlib import Path

HTML = Path(__file__).with_name('siivousvuorot-demo.html').read_text(encoding='utf-8')
results = []
console_errors, page_errors = [], []

def check(name, fn):
    try:
        fn()
        results.append((name, 'PASS', ''))
    except Exception as exc:
        results.append((name, 'FAIL', str(exc)))

def expect(condition, message):
    if not condition:
        raise AssertionError(message)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={"width": 1440, "height": 1100}); page.set_default_timeout(3000)
    page.on('console', lambda msg: console_errors.append(msg.text) if msg.type == 'error' else None)
    page.on('pageerror', lambda exc: page_errors.append(str(exc)))
    page.set_content(HTML, wait_until='domcontentloaded')

    check('Sivu latautuu ja kuusi vuoroa näkyy', lambda: (
        expect(page.locator('#total').inner_text() == '6', 'Vuorojen määrä ei ole 6'),
        expect(page.locator('#open').inner_text() == '1', 'Avoimia vuoroja pitäisi olla 1')
    ))
    check('Reittikartta renderöityy alkutilanteessa', lambda: (
        expect(page.locator('#routeMap svg').count() == 1, 'SVG-kartta puuttuu'),
        expect('Lehtosen koti' in page.locator('#routeMap').inner_text(), 'Korvauskohteen nimi puuttuu'),
        expect(page.locator('#routeSummary .map-chip').count() == 4, 'Reitin yhteenvetotietoja pitäisi olla neljä')
    ))
    check('Reitin dematka-ajat ja -etäisyydet näkyvät', lambda: (
        expect('18 min' in page.locator('#routeSummary').inner_text(), 'Ajoaika ei näy'),
        expect('7.2 km' in page.locator('#routeSummary').inner_text(), 'Etäisyys ei näy'),
        expect('kuvitteellinen' in page.locator('.map-disclaimer').inner_text(), 'Datan rajoitetta ei kerrota')
    ))
    page.locator('#routeEmployee').select_option('aino')
    check('Reitin valinta päivittää työntekijän ja ajoajat', lambda: (
        expect('Aino Heikkinen' in page.locator('#routeStatus').inner_text(), 'Työntekijän nimi ei päivittynyt'),
        expect('24 min' in page.locator('#routeSummary').inner_text(), 'Ainon ajoaika ei päivittynyt'),
        expect('9.1 km' in page.locator('#routeSummary').inner_text(), 'Ainon etäisyys ei päivittynyt')
    ))
    page.locator('#routeEmployee').select_option('emma')

    page.locator('#incident button').click()
    check('Aiemmin kohteessa käynyt työntekijä ehdotetaan ensisijaisena', lambda: (
        expect(page.locator('#cand-emma').count() == 1, 'Emma puuttuu ehdotuksista'),
        expect(not page.locator('#cand-emma').evaluate('(e)=>e.parentElement.querySelectorAll(".candidate")[0] !== e'), 'Emma ei ole ensimmäinen ehdotus')
    ))
    check('Päällekkäisiä työntekijöitä ei ehdoteta vapaina', lambda: (
        expect(page.locator('#cand-mikko').count() == 0, 'Mikko on virheellisesti vapaa ehdokas'),
        expect(page.locator('#cand-sara').count() == 0, 'Sara on virheellisesti vapaa ehdokas')
    ))
    page.locator('#cand-emma').click()
    check('Ehdokkaan valinta päivittää myös reittikartan', lambda: (
        expect(page.locator('#routeEmployee').input_value() == 'emma', 'Reittivalinta ei synkronoitunut'),
        expect('Emma Aalto' in page.locator('#routeStatus').inner_text(), 'Reittikartan työntekijä ei päivittynyt')
    ))
    check('Vahvistus aktivoituu valinnan jälkeen', lambda: expect(not page.locator('#confirm').is_disabled(), 'Vahvistus on pois käytöstä'))
    page.locator('#confirm').click()
    check('Korvaajan osoittaminen päivittää vuoron ja tilannekuvan', lambda: (
        expect(page.locator('#open').inner_text() == '0', 'Avoimia vuoroja pitäisi olla 0'),
        expect('Emma Aalto' in page.locator('#shifts').inner_text(), 'Emma ei näy Lehtosen vuorossa'),
        expect(page.locator('#incidentcount').inner_text() == 'Ei ilmoituksia', 'Poissaoloilmoitus ei poistunut')
    ))

    page.locator('#reset').click()
    page.locator('#incident button').click()
    page.locator('#fallbackDemo').click()
    check('Ei-vapaita-tilanteessa näytetään lähialueen työntekijät', lambda: (
        expect('LÄHIMMÄT TYÖNTEKIJÄT' in page.locator('#candidates').inner_text().upper(), 'Lähialueen työntekijälista puuttuu'),
        expect('Vapaita työntekijöitä ei löytynyt' in page.locator('#candidateNotice').inner_text(), 'Manuaalisen selvityksen ilmoitus puuttuu')
    ))
    check('Lähialueen työntekijöitä ei voi valita automaattisesti', lambda: (
        expect(page.locator('#confirm').is_disabled(), 'Vahvista-painikkeen pitäisi olla pois käytöstä'),
        expect(page.locator('#candidates .candidate.disabled').count() > 0, 'Ehdokkaat eivät ole disabled-tilassa')
    ))
    page.locator('#cancel').click()

    page.locator('#incident button').click()
    page.locator('#cand-emma').click()
    page.evaluate("shifts.push({id:99,start:'08:00',end:'10:00',site:'Uusi päällekkäinen vuoro',postcode:'01200',employee:'emma'})")
    page.locator('#confirm').click()
    check('Päällekkäisyys tarkistetaan uudelleen vahvistushetkellä', lambda: (
        expect('ei ole enää käytettävissä' in page.locator('#toast').inner_text(), 'Konfliktista ei näytetty ilmoitusta'),
        expect(page.locator('#open').inner_text() == '1', 'Avoimen vuoron olisi pitänyt jäädä avoimeksi')
    ))
    page.locator('#cancel').click()
    page.locator('#reset').click()
    check('Alkutilanteen palautus palauttaa simuloidun poissaolon ja kartan', lambda: (
        expect(page.locator('#open').inner_text() == '1', 'Avoimien vuorojen määrä ei palaudu yhteen'),
        expect(page.locator('#routeMap svg').count() == 1, 'Kartta ei palaudu näkyviin')
    ))

    page.set_viewport_size({"width": 390, "height": 844})
    check('Mobiilinäkymässä ei synny vaakasuuntaista ylivuotoa', lambda: expect(
        page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), 'Dokumentti ylittää viewportin leveyden'))
    check('Kartta pysyy mobiilinäkymässä viewportin sisällä', lambda: expect(
        page.locator('#routeMap svg').evaluate('(e)=>e.getBoundingClientRect().width <= window.innerWidth'), 'Kartta ylittää näytön leveyden'))

    fresh = browser.new_page()
    fresh.on('console', lambda msg: console_errors.append(msg.text) if msg.type == 'error' else None)
    fresh.on('pageerror', lambda exc: page_errors.append(str(exc)))
    fresh.set_content(HTML, wait_until='domcontentloaded')
    check('Uusi selainistunto käynnistyy alkutilanteessa', lambda: expect(fresh.locator('#open').inner_text() == '1', 'Avoimien vuorojen määrä ei ole yksi'))
    fresh.close()
    check('Selainkonsolissa ei ole virheitä', lambda: expect(not (console_errors or page_errors), '; '.join(console_errors + page_errors)))
    browser.close()

for name, status, detail in results:
    print(f'{status}: {name}' + (f' — {detail}' if detail else ''))
print(f'\nYhteensä: {sum(status == "PASS" for _, status, _ in results)}/{len(results)} läpäisi')
if any(status == 'FAIL' for _, status, _ in results):
    raise SystemExit(1)
