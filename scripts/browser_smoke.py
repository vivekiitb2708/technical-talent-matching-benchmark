"""Optional browser smoke checks: requires playwright and Chromium (not runtime deps)."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    options={'headless':True,'args':['--no-sandbox']}
    if os.environ.get('CHROMIUM_PATH'): options['executable_path']=os.environ['CHROMIUM_PATH']
    browser=pw.chromium.launch(**options)
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
    # Load the actual generated standalone HTML without making network requests.
    page.set_content((ROOT/'docs/index.html').read_text(encoding='utf-8'),wait_until='load')
    assert page.locator('#matchScore').inner_text()
    page.screenshot(path=str(ROOT/'reports/dashboard-preview.png'),full_page=True)
    page.select_option('#candidate','P02-lead'); assert '100.0' in page.locator('#matchScore').inner_text()
    with page.expect_download() as dl: page.click('#exportMatch')
    assert dl.value.suggested_filename=='match-evaluation.json'
    page.click('#tab-ranking'); assert page.locator('#rubricTable tr').count()==6
    page.select_option('#topK','10'); assert page.locator('#rubricTable tr').count()==11
    with page.expect_download() as dl: page.click('#exportRanking')
    assert dl.value.suggested_filename=='rankings.csv'
    page.click('#tab-results'); assert page.locator('#edges tr').count()==50
    page.screenshot(path=str(ROOT/'reports/results-preview.png'),full_page=True)
    with page.expect_download() as dl: page.click('#exportSummary')
    assert dl.value.suggested_filename=='benchmark-summary.json'
    page.click('#tab-method'); assert page.locator('#method').is_visible()
    page.set_viewport_size({'width':390,'height':844}); page.click('#tab-explorer'); assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
    assert not errors,errors
    browser.close()
(ROOT/'reports/browser_checks.txt').write_text('Local Chromium browser smoke test: passed\nGenerated standalone HTML loaded via set_content (file:// navigation blocked by environment policy), profile selection, exact score, tab navigation, top-K selection, JSON/CSV downloads, 50 edge case rows, mobile viewport, and no JS runtime errors.\n')
print('Browser smoke checks passed')
