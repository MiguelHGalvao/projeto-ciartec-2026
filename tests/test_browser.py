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
        expect(self.page.locator("#app")).to_have_attribute("data-section",section.split("/")[0])
        if section.startswith("nova-zelandia/"):
            expect(self.page.locator("nav.sub a[aria-current=true]")).to_have_attribute("href","#"+section)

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

    def test_redesign_rotas_sem_overflow(self):
        for width in (320, 390, 768, 1440):
            self.page.set_viewport_size({"width": width, "height": 900})
            for section in ("inicio", "oceania", "nova-zelandia/sociedade", "nova-zelandia/genero", "clima", "desigualdade", "solucoes", "quiz", "fontes"):
                self.open(section)
                self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"{width}: {section}")
                expect(self.page.locator("#nav a[aria-current=page]")).to_have_count(1)
                self.assertEqual(self.page.locator('img[src*="assets/images/"]').count(), 0)
        self.assertEqual(self.errors, [])

    def test_capa_editorial_e_navegacao(self):
        self.open("inicio")
        expect(self.page.locator(".cover img")).to_be_visible()
        self.assertTrue(self.page.locator(".cover img").evaluate("(el) => el.complete && el.naturalWidth > 0"))
        expect(self.page.locator(".cover figcaption")).to_contain_text("gerada por IA")
        expect(self.page.locator(".path-card")).to_have_count(6)
        self.page.get_by_role("link", name="Começar a trilha").click()
        expect(self.page.locator("#app h1")).to_have_text("Oceania")
        expect(self.page.locator("#progress")).to_have_attribute("aria-valuenow", "2")

    def test_movimento_reduzido(self):
        self.page.emulate_media(reduced_motion="reduce")
        self.open("desigualdade")
        self.page.locator("#pl").click()
        expect(self.page.locator("#sl")).to_have_value("100")
        self.assertEqual(self.errors, [])

    def test_mapa_contornos_locais_e_nauru(self):
        self.open("oceania")
        expect(self.page.locator("#mapa .geo path")).to_have_count(14)
        self.page.locator('#mapa button[data-r="micronesia"]').click()
        self.page.locator('#mapa .mp button[data-l="nauru"]').click()
        expect(self.page.locator("#mapa .mp h3")).to_have_text("Nauru")
        self.assertEqual(self.errors, [])

    def test_fontes_dos_indicadores_e_quiz(self):
        self.open("nova-zelandia/economia")
        expect(self.page.locator(".dados")).to_contain_text("1,5%")
        expect(self.page.locator(".dados")).to_contain_text("0,326")
        expect(self.page.locator(".dados").get_by_role("link").first).to_have_attribute("href", "https://www.stats.govt.nz/news/economic-snapshot-fuel-prices-fall-in-september-2026-quarter-but-remain-higher-than-a-year-ago/")
        self.section("quiz")
        question=json.loads((ROOT/"data/quiz.json").read_text(encoding="utf-8"))[0]
        self.page.get_by_role("button",name=question["o"][question["c"]],exact=True).click()
        expect(self.page.locator(".fb .source-links a").first).to_be_visible()
        self.assertEqual(self.errors, [])

    def test_capturas_para_homologacao(self):
        output=ROOT/"preview"
        output.mkdir(exist_ok=True)
        for name,width,height,section in [
            ("home-desktop",1440,1000,"inicio"),("home-mobile",390,844,"inicio"),
            ("mapa-mobile",390,844,"oceania"),("economia-desktop",1440,1000,"nova-zelandia/economia"),
            ("clima-desktop",1440,1000,"clima"),("desigualdade-mobile",390,844,"desigualdade")]:
            self.page.set_viewport_size({"width":width,"height":height})
            self.open(section)
            if section=="inicio":
                expect(self.page.locator(".cover img")).to_have_js_property("complete",True)
            if section=="oceania":
                expect(self.page.locator("#mapa .geo path")).to_have_count(14)
            self.page.screenshot(path=str(output/(name+".png")),full_page=True,animations="disabled")
