"""Smoke tests do site estático em Chromium, inclusive sem serviços externos."""
import functools
import json
import threading
import unittest
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(SimpleHTTPRequestHandler, directory=str(ROOT))
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}/"
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.page = self.browser.new_page(viewport={"width": 390, "height": 844})
        self.errors = []
        self.page.on("pageerror", lambda err: self.errors.append(str(err)))
        self.page.route("https://**", lambda route: route.abort())

    def tearDown(self):
        self.page.close()

    def open(self, section="inicio"):
        self.page.goto(self.url + "#" + section)
        expect(self.page.locator("#app h1")).to_be_visible()

    def section(self, section):
        self.page.locator(f'#nav a[href="#{section}"]').click()

    def test_mobile_navegacao_mapa_sem_cdn(self):
        self.open("oceania")
        expect(self.page.locator("#mapa .pt").first).to_be_visible()
        self.page.locator('#mapa button[data-l="nova-zelandia"]').click()
        expect(self.page.locator("#mapa .mp h3")).to_have_text("Nova Zelândia")
        self.section("fontes")
        expect(self.page.locator("#app h1")).to_have_text("Fontes")
        self.assertEqual(self.page.locator('.pn a[href="#"]').count(), 0)
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
        self.assertEqual(self.errors, [])

    def test_simulacao_cancela_ao_navegar(self):
        self.open("desigualdade")
        self.page.locator("#pl").click()
        self.section("solucoes")
        expect(self.page.locator("#app h1")).to_have_text("O que pode ser feito?")
        self.page.wait_for_timeout(250)
        self.section("desigualdade")
        expect(self.page.locator("#sl")).to_have_value("0")
        self.assertEqual(self.errors, [])

    def test_grafico_tabela_proveniencia(self):
        self.open("nova-zelandia/sociedade")
        chart = self.page.locator(".chart").first
        chart.get_by_text("Consultar dados e fontes do gráfico").click()
        expect(chart.locator("table tbody tr")).to_have_count(4)
        expect(chart.get_by_role("link", name="Consultar fonte original ↗")).to_have_attribute("href", "https://www.stats.govt.nz/information-releases/national-and-subnational-period-life-tables-2022-2024/")
        self.assertEqual(self.errors, [])

    def test_quiz_completo_e_reinicio(self):
        self.open("quiz")
        quiz = json.loads((ROOT / "data/quiz.json").read_text(encoding="utf-8"))
        for i, question in enumerate(quiz):
            self.page.get_by_role("button", name=question["o"][question["c"]], exact=True).click()
            self.page.locator("#nx").click()
            if i < len(quiz) - 1:
                expect(self.page.locator("#question")).to_be_focused()
        expect(self.page.locator("#qh")).to_have_text("Quiz concluído!")
        expect(self.page.locator("#qz")).to_contain_text(f"{len(quiz)} de {len(quiz)} questões")
        self.page.locator("#rf").click()
        expect(self.page.locator("#question")).to_have_text(quiz[0]["q"])
        self.assertEqual(self.errors, [])
