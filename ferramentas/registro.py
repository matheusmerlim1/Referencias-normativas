"""Registro das normas: conteudo/normas.json (PÚBLICO, versionado) + conteudo/normas_local.json (LOCAL, .gitignore).

normas_local.json guarda documentos que NÃO podem aparecer no repositório público nem no dados/dados.js — specs de cliente
(Petrobras I-ET de projeto, SBM, Gran, MODEC, Equinor…). Mesmo formato de normas.json; cada entrada recebe "local": true ao carregar.
As fichas-fonte dessas normas ficam em ferramentas/local/docs_*.py (também fora do git) e os resumos em conteudo/resumos_local/.
"""
import json
import os

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PUBLICO = os.path.join(RAIZ, "conteudo", "normas.json")
LOCAL = os.path.join(RAIZ, "conteudo", "normas_local.json")
PASTA_DOCS_LOCAL = os.path.join(RAIZ, "ferramentas", "local")
RESUMOS_LOCAL = os.path.join(RAIZ, "conteudo", "resumos_local")


def _ler(p):
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else []


def normas_publicas():
    return _ler(PUBLICO)


def normas_locais():
    nn = _ler(LOCAL)
    for n in nn:
        n["local"] = True
    return nn


def carregar_normas():
    """Todas as normas (públicas + locais). As locais têm "local": true."""
    pub = normas_publicas()
    ids = {n["id"] for n in pub}
    return pub + [n for n in normas_locais() if n["id"] not in ids]


def ids_locais():
    return {n["id"] for n in normas_locais()}


def gravar_normas(novas, local=False):
    """Acrescenta/completa normas no registro público ou no local (só preenche campos vazios das existentes)."""
    p = LOCAL if local else PUBLICO
    nn = _ler(p)
    ids = {x["id"]: x for x in nn}
    for x in novas:
        x = {k: v for k, v in x.items() if k != "local"}
        if x["id"] in ids:
            ids[x["id"]].update({k: v for k, v in x.items() if k != "id" and not ids[x["id"]].get(k)})
        else:
            nn.append(x)
    json.dump(nn, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
