"""Validação de integridade para os indicadores dos gráficos do CIARTEC."""

import csv
from decimal import Decimal, InvalidOperation
from urllib.parse import urlsplit

FIELDS = {
    "id", "indicador", "grupo", "subgrupo", "valor", "unidade",
    "periodo", "fonte", "url", "status",
}
SCHEMAS = {
    "expectativa_vida": (
        "anos", {(g, s) for g in ("Média nacional", "Māori") for s in ("Homens", "Mulheres")},
    ),
    "salario_semanal_mediano": (
        "NZ$ por semana", {("Homens", "Todos"), ("Mulheres", "Todos")},
    ),
}


def https_url(value):
    try:
        url = urlsplit(value)
        return url.scheme == "https" and bool(url.hostname) and not url.username and not url.password
    except ValueError:
        return False


def validate_records(rows):
    """Rejeita dados inconsistentes antes de criar gráficos ou sobrescrever resultados."""
    if not rows:
        raise ValueError("A base está vazia.")
    seen_ids = set()
    groups = {key: [] for key in SCHEMAS}
    for row in rows:
        if set(row) != FIELDS or any(v is None for v in row.values()):
            raise ValueError("Colunas CSV inválidas ou linha incompleta.")
        ident = row["id"].strip()
        if not ident or ident in seen_ids:
            raise ValueError(f"ID vazio ou duplicado: {ident!r}")
        seen_ids.add(ident)
        ind = row["indicador"]
        if ind not in SCHEMAS:
            raise ValueError(f"{ident}: indicador não configurado: {ind}")
        if row["status"] not in {"verificado", "bruta"}:
            raise ValueError(f"{ident}: status desconhecido")
        try:
            value = Decimal(row["valor"])
        except InvalidOperation as exc:
            raise ValueError(f"{ident}: valor não numérico") from exc
        if not value.is_finite() or value <= 0:
            raise ValueError(f"{ident}: valor precisa ser positivo e finito")
        if ind == "expectativa_vida" and value > 130:
            raise ValueError(f"{ident}: expectativa de vida fora do intervalo de validação")
        if row["status"] == "verificado" and not (
            row["periodo"].strip() and row["fonte"].strip() and https_url(row["url"])
        ):
            raise ValueError(f"{ident}: dado verificado sem período, fonte ou URL HTTPS")
        groups[ind].append(row)

    for ind, items in groups.items():
        unit, expected = SCHEMAS[ind]
        keys = [(r["grupo"], r["subgrupo"]) for r in items]
        if len(keys) != len(set(keys)) or set(keys) != expected:
            raise ValueError(f"{ind}: combinação de grupos faltante, duplicada ou inesperada")
        if any(r["unidade"] != unit for r in items):
            raise ValueError(f"{ind}: unidades incompatíveis")
        periods = {r["periodo"].strip() for r in items if r["periodo"].strip()}
        if len(periods) > 1:
            raise ValueError(f"{ind}: comparação entre períodos diferentes")
    return rows


def read_checked(path):
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None or len(reader.fieldnames) != len(FIELDS) or set(reader.fieldnames) != FIELDS:
            raise ValueError("Cabeçalho CSV inválido.")
        return validate_records(list(reader))
