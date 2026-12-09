"""Fichas-fonte do bloco "acervo D" do acervo T:\ENG\Literature (somente leitura): últimos documentos novos do acervo —
traduções em português de MSS SP (arquivos .doc) e a NR-07 (.doc) — lido por ferramentas/gerar_docs.py. Mesmo formato de FICHAS
em gerar_docs.py.

Os .doc foram convertidos para PDF com o Word (COM, SaveAs2 formato 17) e gravados em referencias/acervo-d/<ID>.pdf (texto nativo,
sem OCR). Origem de cada um em ORIGEM. Títulos/edições lidos na 1ª/2ª página (não do catálogo). Descartes em EXCLUIDOS.
"""

D = "referencias/acervo-d"
N = "T:/ENG/Literature/00 - Miscellaneous/1 - NORMAS"


def doc(id_, arq, titulo, edicao, escopo="", orgao="MSS"):
    return {"id": id_, "arq": arq, "titulo": titulo, "edicao": edicao, "escopo": escopo, "orgao": orgao}


ORIGEM = {
    "MSS-SP-70": f"{N}/MSS SP/MSS SP 70.doc",
    "MSS-SP-71": f"{N}/MSS SP/MSS SP 71 (maio 2002).doc",
    "MSS-SP-72": f"{N}/MSS SP/MSS SP 72.doc",
    "MSS-SP-82": f"{N}/MSS SP/MSS SP 82-1992.doc",
    "MSS-SP-85": f"{N}/MSS SP/MSS SP 85.doc",
    "NR-07": f"{N}/Normas Regulamentadoras MT/NR_07.doc",
}

EXCLUIDOS = {
    "ABNT MB 3472 (nov/1991)": "Estacas — Prova de carga estática (4 págs. escaneadas): edição superada; já temos NBR-12131 (2ª ed., 2006), que a substitui",
    "ABENDI DC 001 (rev. 13, nov/2008)": "1 página: só avisa que foi substituído pela NA-001",
    "ABENDI DC 007 (rev. 1, nov/2002)": "administrativo (crédito estruturado para recertificação nível 3), sem conteúdo técnico",
    "ABENDI DC 013": "9 págs. escaneadas, administrativo (pontuação para renovação nível 2), sem conteúdo técnico",
    "ABENDI DC 016 (rev. 1, out/2007)": "2 págs. administrativas (requisitos mínimos de treinamento), sem conteúdo técnico",
    "ABENDI PR 22 (PR-022 rev. 5, abr/2003)": "procedimento administrativo (reconhecimento de qualificações de outros sistemas)",
    "ABENDI NA-001 rev. 9/11/13": "edições superadas; ABENDI-NA-001 importada é a rev. 14 (out/2013), a mais nova do acervo",
    "ABS MVR Part 2 (jan/2022, Rules for Materials and Welding)": "edição superada: já temos ABS-MW-2-2023 (jul/2023)",
    "ABS MVR Notices and General Information (jan/2022)": "só avisos, lista de edições e resumo de mudanças (sem requisito técnico)",
    "IMCA safe lifting operations (SEL 019/M 187, out/2007)": "edição superada pela IMCA LR 006 Rev. 2.1 (jun/2023), já importada",
    "IMCA Lifting rigging on 'Frog' personnel transfer capsule": "Safety Flash IMCA SF 09/07 de 2 págs. (relato de incidente), não é norma",
    "IMCA guidance register january 2025": "lista de publicações IMCA, não é norma",
    "DNV-OS-H206 (jul/2018)": "1 página: aviso de que foi substituída pela DNVGL-ST-N001, que já temos (DNV-ST-N001)",
    "DIN 3015 parte 1 (pdfcoffee)": "catálogo de fabricante STAUFF (códigos de pedido), não é a norma",
    "DIN 7168 (01 - Books/Desenho Técnico)": "transcrição de 2 págs. do site iron-foundry.com (2012), não é a norma; tolerâncias gerais cobertas por NBR-ISO-2768-1/-2",
    "NORSOK L-001 (L-001 Pipes and Valves.zip)": "não há PDF: é a versão HTML da NORSOK L-001 Rev. 3 (20/09/1999) — ~1 000 páginas .htm (classes de tubulação, "
                                                 "folhas de válvula VDS) e imagens; edição superada (Rev. 3)",
    "IACAS - Guide 40.doc": "fragmento de 6 págs. em imagem: capa, sumário e item 3–4.2 da IACS Rec. 47 (Rev. 1, 1999) e uma página solta da IACS Rec. 20; "
                            "sem as tabelas de tolerância — documento incompleto",
    "MSS SP 71 (março 2004).pdf": "Projeto ABNT 04:009.17-005 (mar/2004, baseado na MSS SP-71:1998), escaneado; não importado por decisão do coordenador "
                                  "(a tradução de mai/2002 em .doc foi importada como MSS-SP-71)",
}


FICHAS = [
    {"id": "acervo-d-mss-valvulas", "titulo": "MSS SP-70, 71, 72, 82 e 85 — válvulas de ferro fundido, esfera e métodos de teste de pressão (traduções em português)",
     "categoria": "Tubulação e flanges", "agrupar": "documento",
     "resumo": "Tabelas e figuras das traduções em português (5) de práticas padrão MSS: SP-70 (gaveta de ferro fundido), SP-71 (retenção de "
               "portinhola de ferro fundido cinzento), SP-72 (esfera flangeada/solda de topo), SP-82 (métodos de teste de pressão de válvulas) "
               "e SP-85 (globo e angular de ferro fundido).",
     "docs": [
         doc("MSS-SP-70", f"{D}/MSS-SP-70.pdf",
             "MSS SP-70 — Válvulas gaveta de ferro fundido com extremidades roscada e flangeada — Requisitos (tradução; texto-base ABNT CE 04:009.17.009)",
             "tradução da MSS SP-70:1998 (texto ABNT de mai/2002)"),
         doc("MSS-SP-71", f"{D}/MSS-SP-71.pdf",
             "MSS SP-71 — Válvulas de retenção de portinhola de ferro fundido cinzento com extremidades roscada e flangeada — Requisitos (tradução; texto-base ABNT CE 04:009.17.010)",
             "tradução da MSS SP-71:1997 (texto ABNT de mai/2002)"),
         doc("MSS-SP-72", f"{D}/MSS-SP-72.pdf",
             "MSS SP-72-1999 — Válvulas de esfera com extremidades flangeadas ou solda de topo para serviços gerais (tradução)",
             "1999 (tradução em português)"),
         doc("MSS-SP-82", f"{D}/MSS-SP-82.pdf",
             "MSS SP-82 — Métodos de teste de pressão de válvulas (tradução)",
             "1992 (tradução em português)"),
         doc("MSS-SP-85", f"{D}/MSS-SP-85.pdf",
             "MSS SP-85 — Válvulas globo e angular de ferro fundido com extremidades roscada e flangeada — Requisitos (tradução; texto-base ABNT CE 04:009.17.011)",
             "tradução da MSS SP-85:1994 (texto ABNT de mai/2002)"),
     ]},
    {"id": "acervo-d-nr-07", "titulo": "NR-07 — Programa de Controle Médico de Saúde Ocupacional (PCMSO), redação anterior a 2020",
     "categoria": "Segurança do trabalho", "agrupar": "documento",
     "resumo": "Quadros e itens da NR-07 (PCMSO) na redação anterior à reformulação de 2020 (Anexo I do Quadro II pela Portaria SSST 19/1998).",
     "docs": [
         doc("NR-07", f"{D}/NR-07.pdf",
             "NR-07 — Programa de Controle Médico de Saúde Ocupacional (PCMSO)",
             "redação anterior a 2020 (inclui o Anexo I do Quadro II da Portaria SSST 19, de 09/04/1998); superada pela Portaria SEPRT 6.734/2020",
             orgao="NR"),
     ]},
]
