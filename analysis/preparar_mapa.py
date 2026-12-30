"""Seleciona contornos Natural Earth 1:50m a partir do GeoJSON oficial baixado.
Uso: python analysis/preparar_mapa.py ne_50m_admin_0_countries.geojson
Dados: https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_50m_admin_0_countries.geojson
Licença: https://www.naturalearthdata.com/about/terms-of-use/
Blob de origem consultado em 30/12/2026: 9d99f26dc470fcdbd08b062c813005acbdf73ccb
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def select(source, locais):
    def round_coords(x):
        return [round_coords(y) for y in x] if isinstance(x, list) else round(x, 4)
    features = []
    for local in locais:
        candidates = [f for f in source["features"] if f["properties"].get("ISO_N3") == local["iso"]]
        if len(candidates) != 1:
            raise ValueError(f"ISO ausente ou ambíguo: {local['iso']}")
        geo = candidates[0]["geometry"]
        if geo["type"] not in {"Polygon", "MultiPolygon"}:
            raise ValueError(f"Geometria inválida: {local['iso']}")
        features.append({"type": "Feature", "properties": {"iso":local["iso"],"name":local["en"]}, "geometry":{"type":geo["type"],"coordinates":round_coords(geo["coordinates"])}})
    return {"type": "FeatureCollection", "features": features}

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    args=parser.parse_args()
    raw=args.source.read_bytes()
    print("Hash Git blob:", hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest())
    locais=json.loads((ROOT/"data/mapa.json").read_text(encoding="utf-8"))["locais"]
    fc=select(json.loads(raw),locais)
    out=ROOT/"assets/geo/oceania.geojson"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(fc,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf-8")
    print(len(fc["features"]), "países; contornos locais")
