"""Checks the Course information step: module limits, live schedule rule, and the live error summary.
Run: python3 tests/intake_validation.py [path-to-chrome]. Needs Playwright for Python."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
APP = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
CHROME = sys.argv[1] if len(sys.argv) > 1 else None
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': CHROME} if CHROME else {}), args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':1100,'height':900}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.add_init_script("localStorage.setItem('tcb.welcomed','1')")
        await pg.goto(APP); await pg.wait_for_timeout(200)
        for k,v in {'#prefix':'MGMT','#number':'363','#credits':'3','#title':'Organizational Behavior','#catalog':'Desc','#vision':'Vision','#start':'2027-01-19','#end':'2027-05-07','#iname':'Sam Taylor','#iemail':'sam.taylor@tamu.edu'}.items(): await pg.fill(k,v)
        await pg.check('input[name=cloStatus][value=no]'); await pg.fill('#ploList input','PLO 1')
        await pg.select_option('#format','Online with live sessions')
        await pg.fill('#modules','0'); print('note 0:', await pg.inner_text('#modulesNote'))
        await pg.click('button[type=submit]'); await pg.wait_for_timeout(150)
        print('summary:', (await pg.inner_text('#errSummary')).replace('\n',' | '))
        hl = await pg.evaluate("[...document.querySelectorAll('.field.has-err')].map(f => f.querySelector('.fieldErr').textContent)")
        print('highlighted:', hl)
        await pg.click('#errSummary a[href="#live"]'); await pg.wait_for_timeout(150)
        print('summary link focuses:', await pg.evaluate('document.activeElement.id'))
        await pg.locator('.field.has-err').first.scroll_into_view_if_needed(); await pg.screenshot(path='/tmp/intake_errors.png')
        await pg.fill('#modules','30'); print('note 30:', await pg.inner_text('#modulesNote'))
        await pg.fill('#modules','14'); print('note 14:', await pg.inner_text('#modulesNote'))
        print('summary after fixing modules:', (await pg.inner_text('#errSummary')).replace('\n',' | '))
        await pg.fill('#live','Tuesdays 6 to 7 pm CT weekly'); await pg.wait_for_timeout(100)
        print('summary after live:', (await pg.inner_text('#errSummary')).replace('\n',' | '))
        await pg.check('input[name=liveRequired][value=yes]'); await pg.wait_for_timeout(100)
        print('summary after required question:', (await pg.inner_text('#errSummary')).replace('\n',' | '))
        print('highlighted after fixing:', await pg.locator('.field.has-err').count())
        await pg.click('button[type=submit]'); await pg.wait_for_timeout(150)
        print('step2:', await pg.is_visible('#step2'), 'errors', errs)
        # 16 modules from Tue Jan 19 to Fri May 7 put the last Sunday due date after the end date
        await pg.click('nav.steps button[data-step="1"]'); await pg.fill('#modules','16'); await pg.wait_for_timeout(100)
        print('end-date box shown:', await pg.is_visible('#finalDueBox'), '|', await pg.inner_text('#finalDueMsg'))
        await pg.click('button[type=submit]'); await pg.wait_for_timeout(150)
        print('summary with conflict:', (await pg.inner_text('#errSummary')).replace('\n',' | '))
        await pg.check('#finalOnEnd'); await pg.wait_for_timeout(100)
        print('summary after moving date:', (await pg.inner_text('#errSummary')).replace('\n',' | '))
        await pg.click('button[type=submit]'); await pg.wait_for_timeout(150)
        print('step2 after moving date:', await pg.is_visible('#step2'), 'errors', errs)
        await b.close()
asyncio.run(main())
