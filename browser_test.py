"""Optional browser integration test: Python playwright + Chromium; no runtime dependency."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from urllib.parse import quote
import tempfile, os
ROOT=Path(__file__).resolve().parent
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT.parent)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/{quote(ROOT.name)}/'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
    ctx=browser.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,color_scheme='dark',accept_downloads=True)
    page=ctx.new_page(); errors=[]; external=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r: external.append(r.url) if not r.url.startswith((url,'blob:','data:')) else None)
    page.on('dialog',lambda d:d.accept())
    page.goto(url);page.wait_for_selector('#app:not([hidden])');page.evaluate('navigator.serviceWorker.ready');page.wait_for_function('!!navigator.serviceWorker.controller')
    def click(action,id=None,scope=page):
        selector=f'[data-action="{action}"]'+(f'[data-id="{id}"]' if id else '')
        scope.locator(selector).first.click()
    def fill(name,value): page.locator(f'#dialog [name="{name}"]').fill(value)
    def save():
        page.locator('#dialog button[type=submit]').click();page.wait_for_selector('#dialog',state='hidden')
    def nav(action):click(action,scope=page.locator('#nav'))
    assert page.locator('h1').inner_text()=='Dashboard'
    if os.environ.get('PHOTOLOG_SCREENSHOT'):page.screenshot(path=os.environ['PHOTOLOG_SCREENSHOT'],full_page=True)
    click('edit-tiles');click('tile-down','equipment');click('edit-tiles');assert page.locator('[data-tile]').first.get_attribute('data-tile')=='calculators'
    nav('calculators');click('open-calc','shutter');assert '1/50 s' in page.locator('#result').inner_text();page.locator('[name=fps]').fill('50');assert '1/100 s' in page.locator('#result').inner_text();click('save-preset');fill('name','Test 50 fps');save();assert page.get_by_text('Test 50 fps').count()==1
    nav('equipment');click('new-equipment');fill('brand','Test');fill('model','Camera A');fill('spec1','36 × 24');save();assert page.get_by_text('Test Camera A').count()==1
    page.locator('#equipment-search').fill('missing');assert page.get_by_text('Keine Treffer').count()==1;page.locator('#equipment-search').fill('Camera A');assert page.get_by_text('Test Camera A').count()==1
    nav('projects');click('new-project');fill('title','Testprojekt');fill('description','Synthetic concept');save();assert page.locator('h1').inner_text()=='Testprojekt'
    click('project-tab','ideas');click('new-idea');fill('text','Gegenlicht');save();assert page.get_by_text('Gegenlicht').count()==1
    click('project-tab','mood');click('new-mood');page.locator('#dialog [name=photo]').set_input_files(str(ROOT/'icon-192.png'));fill('caption','Testreferenz');save();assert page.get_by_text('Testreferenz').count()==1
    click('project-tab','shots');click('new-shot');fill('text','Wide shot');save();page.locator('[data-action=toggle-shot]').check();page.wait_for_function("document.querySelector('.shot').classList.contains('done')")
    click('project-tab','equipment');click('assign-equipment');page.locator('#dialog [name=equipment]').check();save();assert page.get_by_text('Test Camera A').count()==1
    nav('settings');page.locator('[name=theme]').select_option('light');page.wait_for_function("document.documentElement.dataset.theme==='light'")
    click('export');fill('password','synthetic-test-passphrase');fill('repeat','synthetic-test-passphrase');
    with page.expect_download() as d:page.locator('#dialog button[type=submit]').click()
    page.wait_for_selector('#dialog',state='hidden')
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'backup.photolog';d.value.save_as(f);assert 'Testprojekt' not in f.read_text()
        click('clear');page.wait_for_function("document.documentElement.dataset.theme==='dark'");nav('projects');assert page.get_by_text('Dein erstes Projekt').count()==1
        nav('settings');click('import');page.locator('#dialog [name=file]').set_input_files(str(f));fill('password','synthetic-test-passphrase');page.locator('#dialog input[type=checkbox]').check();save()
    assert page.evaluate("document.documentElement.dataset.theme")=='light';nav('projects');assert page.get_by_text('Testprojekt').count()==1
    ctx.set_offline(True);page.reload();page.wait_for_selector('#app:not([hidden])');assert page.locator('[data-tile]').first.get_attribute('data-tile')=='calculators';nav('projects');click('open-project');click('project-tab','mood');assert page.get_by_text('Testreferenz').count()==1
    click('project-tab','shots');assert page.locator('[data-action=toggle-shot]').is_checked();click('project-tab','equipment');assert page.get_by_text('Test Camera A').count()==1
    nav('equipment');click('edit-equipment');fill('model','Camera B');save();assert page.get_by_text('Test Camera B').count()==1;click('edit-equipment');click('modal-delete');page.wait_for_selector('#dialog',state='hidden');nav('projects');click('open-project');click('project-tab','equipment');assert page.get_by_text('Keine Ausrüstung zugeordnet').count()==1
    assert not external,external;assert not errors,errors
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    browser.close()
server.shutdown();print('PASS: mobile Chromium – dashboard order, calculator/preset, equipment search/edit/delete, project/idea/moodboard/shot/equipment, theme, encrypted backup/import/clear, offline reload, persistence, no external requests, no page errors, no horizontal overflow.')
