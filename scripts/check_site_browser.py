#!/usr/bin/env python3
"""Smoke-test the real built site in Chromium, including responsive layouts."""
import functools
import json
import os
import shutil
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass

handler = functools.partial(QuietHandler, directory=str(ROOT / "_site"))
server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"

def isolate(page):
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())

try:
    with sync_playwright() as p:
        path = os.environ.get("CHROME_BIN") or shutil.which("google-chrome")
        options = {"executable_path": path} if path else {}
        browser = p.chromium.launch(**options, args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1440, "height": 1000}, accept_downloads=True)
        isolate(page)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.emulate_media(color_scheme="light")
        page.goto(base)
        expect(page.locator(".hero")).to_be_visible()
        expect(page.locator(".civil-card")).to_have_count(50)
        expect(page.locator(".lesson-card")).to_have_count(5)
        expect(page.locator(".deep-topic-card")).to_have_count(4)
        page.goto(base+"#journey")
        expect(page.locator("#journey-count")).to_contain_text("50 / 50")
        expect(page.locator(".atlas-relation")).to_have_count(8)
        page.locator(".journey-era[data-era='lifeai']").click()
        expect(page.locator("#journey-count")).to_contain_text("6 / 50")
        page.locator("#journey-clear").click()
        page.locator("#journey-q").fill("青霉素")
        expect(page.locator("#journey-card-list")).to_contain_text("辉瑞")
        page.goto(base+"#journey/pfizer")
        expect(page.locator("#journey-count")).to_contain_text("1 / 50")
        expect(page.locator(".journey-card details")).to_have_attribute("open","")
        expect(page.locator(".journey-result strong")).to_contain_text("35 → 45")
        page.locator("#journey-stage").select_option("0")
        expect(page.locator(".journey-result strong")).to_contain_text("35 → 35")
        page.locator("#journey-sim").select_option("medicine")
        expect(page.locator(".journey-result strong")).to_contain_text("16 → 20")
        page.goto(base+"history/civilization/deep/journey-cards.html#journey-pfizer")
        expect(page.locator("a[name='journey-pfizer']")).to_be_attached()
        page.goto(base+"#atlas")
        expect(page.locator("#atlas-map-result img")).to_be_visible()
        page.locator("#atlas-map").select_option("atlas-digital")
        expect(page.locator("#atlas-map-result img")).to_have_attribute("src","history/civilization/deep/atlas-digital.svg")
        page.locator("#atlas-evidence").select_option("已披露")
        expect(page.locator("#atlas-rel-count")).to_contain_text("14 条")
        page.locator("#atlas-evidence").select_option("能力依赖")
        expect(page.locator("#atlas-rel-count")).to_contain_text("5 条")
        page.locator("#decision-q").fill("辉瑞")
        expect(page.locator("#decision-count")).to_contain_text("1 / 50")
        page.locator("#decision-results details summary").click()
        expect(page.locator("#decision-results details")).to_contain_text("停止条件")
        expect(page.locator(".atlas-quiz")).to_have_count(5)
        page.locator(".atlas-quiz summary").first.click()
        expect(page.locator(".atlas-quiz").first).to_contain_text("互补")
        page.goto(base)
        page.locator(".deep-topic-card a[href='history/civilization/deep/decisions.html']").first.click()
        expect(page.locator("a[name='decision-pfizer']")).to_be_attached()
        page.goto(base)
        expect(page.locator(".deep-topic-card")).to_have_count(4)
        expect(page.locator(".civil-card .people-founders")).to_have_count(50)
        apple=page.locator(".civil-card[data-slug='03-apple']")
        expect(apple).to_contain_text("Apple Inc.")
        apple.locator("summary").click()
        expect(apple.locator(".people-details")).to_contain_text("Stay hungry")
        page.goto(base+"history/civilization/founders-compute.html#bio-03-apple")
        expect(page.locator("a[name='bio-03-apple']")).to_be_attached()
        page.goto(base)
        page.goto(base+"history/civilization/lesson-ai.html")
        expect(page.locator("h1").first).to_contain_text("人工智能第一课")
        expect(page.locator(".prose")).to_contain_text("参考答案")
        page.goto(base)
        expect(page.locator(".civil-section")).to_have_count(7)
        expect(page.locator(".civil-card[data-slug=corning]")).to_contain_text("光纤")
        expect(page.locator(".civil-card[data-slug=trumpf]")).to_contain_text("激光")
        expect(page.locator(".civil-card[data-slug=pfizer]")).to_contain_text("青霉素")
        expect(page.locator(".civil-card[data-slug=crispr]")).to_be_attached()
        page.locator(".civil-hero .visual-open").click()
        expect(page.locator("#image-dialog")).to_be_visible()
        page.locator("#close-image").click()
        page.locator(".civil-nav button").nth(2).click()
        expect(page.locator("#civil-light")).to_be_attached()
        page.goto(base+"history/civilization/corning.html")
        expect(page.locator("h1").first).to_contain_text("康宁")
        page.goto(base)
        expect(page.locator("#theme")).to_have_attribute("aria-label","切换深色模式")
        page.locator("#theme").click()
        expect(page.locator("html")).to_have_class("night")
        assert page.evaluate("localStorage.getItem('zgpeace.home.theme')") == "dark"
        expect(page.locator(".home-link")).to_have_attribute("href","https://zgpeace.github.io/")
        page.goto(base + "#companies")
        page.locator("#company-q").fill("AWS")
        expect(page.locator("#cards")).to_contain_text("Amazon")
        expect(page.locator("#cards .company-illustration").first).to_be_visible()
        page.locator("#clear-company").click()
        expect(page.locator("#company-q")).to_have_value("")
        expect(page.locator("#results")).to_contain_text(str(len(json.loads((ROOT / "_site/assets/book.json").read_text())["companies"])))
        page.select_option("#era", label="1750–1849 蒸汽与机械化")
        expect(page.locator("#cards")).to_contain_text("博尔顿与瓦特")
        page.select_option("#company-sort", "chronological")
        expect(page.locator("#cards article").first).to_contain_text("韦奇伍德")
        page.locator("#clear-company").click()
        page.locator("#company-q").fill("高通")
        expect(page.locator("#cards")).to_contain_text("Qualcomm")
        page.locator("#cards a[href='#company/103-qualcomm']").first.click()
        expect(page.locator("h1")).to_contain_text("Qualcomm")
        page.goto(base + "products/103-qualcomm.html#p03")
        expect(page.locator("a[name='p03']")).to_be_attached()
        page.goto(base + "#companies")
        page.locator("#company-q").fill("AWS")
        page.locator("#cards a[href='#company/01-amazon']").first.click()
        expect(page.locator("h1")).to_contain_text("Amazon")
        page.goto(base + "#products/01-amazon")
        page.locator("#product-q").fill("Lambda")
        expect(page.locator("#cards")).to_contain_text("AWS Lambda")
        page.locator("#cards a[href='products/01-amazon.html#p08']").first.click()
        expect(page.locator("a[name='p08']")).to_be_attached()
        expect(page.locator("html")).to_have_class("night")
        page.locator("#theme").click()
        expect(page.locator("#theme")).to_have_attribute("aria-label","切换深色模式")
        page.locator("#mark-read").click()
        page.goto(base + "#gallery")
        page.locator("#gallery-company").select_option("01-amazon")
        page.locator("#cards .visual-open").first.click()
        expect(page.locator("#image-dialog")).to_be_visible()
        page.locator("#close-image").click()
        page.goto(base + "#timeline")
        page.locator("#timeline-company").select_option("51-nvidia")
        expect(page.locator(".panel h2")).to_contain_text("NVIDIA")
        page.goto(base + "#topics")
        expect(page.locator(".card")).to_have_count(11)
        page.goto(base + "#data")
        expect(page.locator(".barrow")).to_have_count(3)
        page.locator("#chart").select_option("pay")
        page.locator("#chart-market").select_option("cn")
        expect(page.locator("#chart-result")).to_contain_text("中国大陆")
        expect(page.locator(".barrow").first).to_be_visible()
        page.locator("#dataset").select_option("pay")
        page.locator("#ds-scope").select_option("cn")
        page.locator("#data-q").fill("腾讯")
        expect(page.locator("#table-result")).to_contain_text("Tencent")
        page.goto(base + "#practice")
        page.locator("#practice-problem").fill("验证客户的需求")
        with page.expect_download() as d:
            page.locator("#export-practice").click()
        assert d.value.suggested_filename == "SMART-business-practice.md"
        page.reload()
        expect(page.locator("#practice-problem")).to_have_value("验证客户的需求")
        assert not errors, errors

        mobile = browser.new_page(viewport={"width":390,"height":844}, device_scale_factor=1,
                                  is_mobile=True, has_touch=True)
        isolate(mobile)
        mobile.on("pageerror", lambda e: errors.append(str(e)))
        for route, selector in [("home",".hero"), ("companies","#company-q"),
                                ("products/01-amazon","#product-q"), ("gallery","#gallery-q"),
                                ("timeline","#timeline-company"), ("topics",".card"),
                                ("data","#dataset"), ("practice","#practice-problem"), ("atlas","#atlas-map"), ("journey",".journey-era")]:
            mobile.goto(base + "#" + route)
            expect(mobile.locator(selector).first).to_be_visible()
            assert mobile.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), route
        assert not errors, errors
        browser.close()
    print("PASS: desktop and mobile browser interactions, 10 mobile views, theme sharing and catalogue reset, local SMART export and persistence.")
finally:
    server.shutdown()
    server.server_close()
