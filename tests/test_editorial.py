"""Validação editorial e geoespacial independente do navegador."""
import json
import math
import unittest
from pathlib import Path
from urllib.parse import urlparse
from datetime import date

ROOT=Path(__file__).resolve().parents[1]

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

class EditorialTests(unittest.TestCase):
    def setUp(self):
        self.c=load("data/conteudo.json")
        self.f=load("data/fontes.json")
        self.q=load("data/quiz.json")
        self.m=load("data/mapa.json")
        self.ids={f["id"] for f in self.f}
        self.sections=[self.c["oceania"],self.c["clima"],self.c["des"],self.c["sol"],*self.c["nz"]["dims"]]

    def test_fontes_sem_ids_duplicados_validas(self):
        self.assertEqual(len(self.ids),len(self.f))
        for f in self.f:
            self.assertEqual(urlparse(f["url"]).scheme,"https")
            self.assertTrue(urlparse(f["url"]).netloc)
            self.assertTrue(f["titulo"] and f["sustenta"] and f["modo_consulta"])
            self.assertLessEqual(date.fromisoformat(f["acesso"]),date.today())

    def test_indicadores_e_perguntas_rastreaveis(self):
        for s in self.sections:
            self.assertTrue(s["texto_fontes"])
            self.assertTrue(set(s["texto_fontes"]) <= self.ids)
            for d in s.get("dados",[]):
                for key in ("valor","unidade","periodo","definicao","fonte","fontes_ids"):
                    self.assertTrue(d[key],key)
                self.assertEqual(d["status"],"publicado")
                self.assertTrue(set(d["fontes_ids"]) <= self.ids)
        for q in self.q:
            self.assertTrue(q["fontes_ids"] and set(q["fontes_ids"]) <= self.ids)
            self.assertIn(q["c"],range(len(q["o"])))
            self.assertEqual(len(q["o"]),len(set(q["o"])))

    def test_pesquisa_bruta_fora_payload(self):
        for s in self.sections:
            self.assertNotIn("bruta",s)
            self.assertNotIn("quem",s)
        js=(ROOT/"js/app.js").read_text(encoding="utf-8")
        self.assertNotIn("DEV",js)
        self.assertNotIn("Pesquisa bruta",js)

    def test_contornos_14_paises_e_aneis_validos(self):
        geo=load("assets/geo/oceania.geojson")
        self.assertEqual(geo["type"],"FeatureCollection")
        self.assertEqual(len(self.m["locais"]),14)
        self.assertEqual(len(geo["features"]),14)
        self.assertEqual({f["properties"]["iso"] for f in geo["features"]},{p["iso"] for p in self.m["locais"]})
        for f in geo["features"]:
            g=f["geometry"];self.assertIn(g["type"],("Polygon","MultiPolygon"))
            polys=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
            self.assertTrue(polys)
            for poly in polys:
                for ring in poly:
                    self.assertGreaterEqual(len(ring),4)
                    self.assertEqual(ring[0],ring[-1])
                    for x,y in ring:
                        self.assertTrue(math.isfinite(x) and math.isfinite(y))
                        self.assertTrue(-180 <= x <= 180 and -90 <= y <= 90)
        self.assertLess((ROOT/"assets/geo/oceania.geojson").stat().st_size,150_000)
        self.assertNotIn("cdn.jsdelivr", (ROOT/"js/mapa.js").read_text(encoding="utf-8"))
