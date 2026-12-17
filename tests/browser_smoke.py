"""Exercise the published interface at phone and desktop sizes."""
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import os,threading
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
def exercise(page,url):
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.add_init_script("Object.defineProperty(navigator,'globalPrivacyControl',{get:()=>true})")
    page.goto(url,wait_until='domcontentloaded',timeout=90000)
    page.locator('#work').wait_for(timeout=45000)
    assert page.title() and page.locator('link[rel=canonical]').count()==1
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.select_option('#shelf','yearbook')
    assert '$3.15' in page.inner_text('#receipt') and '$55.04' in page.inner_text('#comparebox')
    assert page.locator('#comparebox a[href*="pantryprices/"]').count()==1
    assert page.locator('#comparebox a[href*="inflation-basket/"]').first.get_attribute("href").endswith("#receipt=3150&from=1935&to=2008")
    page.click('#play')
    assert page.locator('#choices button').count()==4 and not page.locator('#receipt a').count()
    page.locator('#choices button').first.click()
    assert page.locator('#receipt a').count()==5
    page.click('#use')
    page.select_option('#shelf','survey')
    page.fill('#filter','eggs')
    page.get_by_role('button',name='Add one Eggs',exact=True).click()
    assert '2 ×' in page.inner_text('#receipt')
    page.click('#clear')
    assert 'Add a grocery' in page.inner_text('#receipt')
    assert not page.locator('#comparebox a[href*="inflation-basket/"]').count()
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    before=page.inner_text("#receipt")
    page.click('#share')
    assert '#' in page.url
    page.reload(wait_until='domcontentloaded',timeout=90000)
    page.locator('#work').wait_for(timeout=45000)
    assert page.inner_text("#receipt")==before
    # Open two different shared receipts in the same tab and go back.
    base=url.split('#')[0]
    page.goto(base+'#via=pantryprices&s=yearbook&p=1935&c=2008&q=bacon.2,eggs.1,butter.1')
    expect(page.locator('#receipt .total')).to_contain_text('$1.95')
    page.goto(base+'#s=yearbook&p=1935&c=2008')
    expect(page.locator('#receipt .total')).to_contain_text('$3.15')
    page.go_back()
    expect(page.locator('#receipt .total')).to_contain_text('$1.95')
    page.goto(base+'#via=pantryprices&s=yearbook&p=1935&c=2008&q=bacon.2,unknown.1')
    expect(page.locator('#description')).to_contain_text('No items were imported')
    assert not page.locator('#comparebox a[href*="inflation-basket/"]').count()
    assert not errors,errors
if __name__=='__main__':
    live=os.environ.get('LIVE_URL')
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT/'dist')))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        proxy={'server':os.environ['HTTPS_PROXY']} if live and 'HTTPS_PROXY' in os.environ else None
        browser=p.chromium.launch(proxy=proxy)
        for width in (1280,320):
            page=browser.new_page(viewport=dict(width=width,height=880),ignore_https_errors=bool(live and proxy))
            exercise(page,live or f'http://127.0.0.1:{server.server_port}/')
            print('Passed',width,flush=True)
            page.close()
        browser.close()
    server.shutdown()
