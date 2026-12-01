from playwright.sync_api import sync_playwright
from pathlib import Path
html = Path('/mnt/data/siivousvuorot-demo.html').read_text()
results=[]
console_errors=[]
page_errors=[]

def check(name, fn):
    try:
        fn()
        results.append((name, 'PASS', ''))
    except Exception as e:
        results.append((name, 'FAIL', str(e)))

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    page.on('console', lambda msg: console_errors.append(msg.text) if msg.type == 'error' else None)
    page.on('pageerror', lambda exc: page_errors.append(str(exc)))
    page.set_content(html, wait_until='domcontentloaded')

    check('Sivu latautuu ja kuusi vuoroa näkyy', lambda: (
        (_ for _ in ()).throw(AssertionError('Vuorojen määrä ei ole 6')) if page.locator('#total').inner_text() != '6' else None,
        (_ for _ in ()).throw(AssertionError('Avoimia vuoroja pitäisi olla 1')) if page.locator('#open').inner_text() != '1' else None
    ))

    page.locator('#incident button').click()
    check('Aiemmin kohteessa käynyt työntekijä ehdotetaan ensisijaisena', lambda: (
        (_ for _ in ()).throw(AssertionError('Emma puuttuu ehdotuksista')) if page.locator('#cand-emma').count()!=1 else None,
        (_ for _ in ()).throw(AssertionError('Emma ei ole ensimmäinen ehdotus')) if page.locator('#candidates').locator('#cand-emma').evaluate('(e)=>e.parentElement.querySelectorAll(".candidate")[0] !== e') else None
    ))
    check('Päällekkäisiä työntekijöitä ei ehdoteta vapaina', lambda: (
        (_ for _ in ()).throw(AssertionError('Mikko on virheellisesti vapaa ehdokas')) if page.locator('#cand-mikko').count() else None,
        (_ for _ in ()).throw(AssertionError('Sara on virheellisesti vapaa ehdokas')) if page.locator('#cand-sara').count() else None
    ))
    page.locator('#cand-emma').click()
    check('Vahvistus aktivoituu valinnan jälkeen', lambda: (_ for _ in ()).throw(AssertionError('Vahvistus on pois käytöstä')) if page.locator('#confirm').is_disabled() else None)
    page.locator('#confirm').click()
    check('Korvaajan osoittaminen päivittää vuoron ja tilannekuvan', lambda: (
        (_ for _ in ()).throw(AssertionError('Avoimia vuoroja pitäisi olla 0')) if page.locator('#open').inner_text()!='0' else None,
        (_ for _ in ()).throw(AssertionError('Emma ei näy Lehtosen vuorossa')) if 'Emma Aalto' not in page.locator('#shifts').inner_text() else None,
        (_ for _ in ()).throw(AssertionError('Poissaoloilmoitus ei poistunut')) if page.locator('#incidentcount').inner_text()!='Ei ilmoituksia' else None
    ))

    # Reset then exercise no-available fallback.
    page.locator('#reset').click()
    page.locator('#incident button').click()
    page.locator('#fallbackDemo').click()
    check('Ei-vapaita-tilanteessa näytetään lähialueen työntekijät', lambda: (
        (_ for _ in ()).throw(AssertionError('Lähialueen työntekijälistaa ei näy')) if 'LÄHIMMÄT TYÖNTEKIJÄT' not in page.locator('#candidates').inner_text().upper() else None,
        (_ for _ in ()).throw(AssertionError('Manuaalisen selvityksen ilmoitus puuttuu')) if 'Vapaita työntekijöitä ei löytynyt' not in page.locator('#candidateNotice').inner_text() else None
    ))
    check('Lähialueen työntekijöitä ei voi valita automaattisesti', lambda: (
        (_ for _ in ()).throw(AssertionError('Vahvista-painikkeen pitäisi olla pois käytöstä')) if not page.locator('#confirm').is_disabled() else None,
        (_ for _ in ()).throw(AssertionError('Ehdokkaat eivät ole disabled-tilassa')) if page.locator('#candidates .candidate.disabled').count()==0 else None
    ))
    page.locator('#cancel').click()

    # Check conflict is revalidated at commit time, simulating a schedule change after opening the modal.
    page.locator('#incident button').click()
    page.locator('#cand-emma').click()
    page.evaluate("shifts.push({id:99,start:'08:00',end:'10:00',site:'Uusi päällekkäinen vuoro',postcode:'01200',employee:'emma'})")
    page.locator('#confirm').click()
    check('Päällekkäisyys tarkistetaan uudelleen vahvistushetkellä', lambda: (
        (_ for _ in ()).throw(AssertionError('Konfliktista ei näytetty ilmoitusta')) if 'ei ole enää käytettävissä' not in page.locator('#toast').inner_text() else None,
        (_ for _ in ()).throw(AssertionError('Avoimen vuoron olisi pitänyt jäädä avoimeksi')) if page.locator('#open').inner_text()!='1' else None
    ))
    page.locator('#cancel').click()
    page.locator('#reset').click()
    check('Alkutilanteen palautus palauttaa myös simuloidun poissaolon', lambda: (_ for _ in ()).throw(AssertionError('Avoimen vuoron määrä ei palaudu yhteen')) if page.locator('#open').inner_text()!='1' else None)

    # Responsive smoke test.
    page.set_viewport_size({"width":390,"height":844})
    check('Mobiilinäkymässä ei synny vaakasuuntaista ylivuotoa', lambda: (
        (_ for _ in ()).throw(AssertionError('Dokumentti ylittää viewportin leveyden')) if page.evaluate('document.documentElement.scrollWidth > window.innerWidth') else None
    ))
    fresh = browser.new_page()
    fresh.on('console', lambda msg: console_errors.append(msg.text) if msg.type == 'error' else None)
    fresh.on('pageerror', lambda exc: page_errors.append(str(exc)))
    fresh.set_content(html, wait_until='domcontentloaded')
    check('Uusi selainistunto käynnistyy demon alkutilanteessa', lambda: (_ for _ in ()).throw(AssertionError('Avoimien vuorojen määrä ei ole yksi')) if fresh.locator('#open').inner_text()!='1' else None)
    fresh.close()

    check('Selainkonsolissa ei ole virheitä', lambda: (
        (_ for _ in ()).throw(AssertionError('; '.join(console_errors+page_errors))) if console_errors or page_errors else None
    ))
    browser.close()

for name,status,detail in results:
    print(f'{status}: {name}' + (f' — {detail}' if detail else ''))
print(f'\nYhteensä: {sum(s=="PASS" for _,s,_ in results)}/{len(results)} läpäisi')
if any(s=='FAIL' for _,s,_ in results): raise SystemExit(1)
