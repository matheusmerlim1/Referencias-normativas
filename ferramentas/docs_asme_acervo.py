"""Fichas-fonte do bloco "ASME restante" do acervo T:\ENG\Literature (somente leitura): normas ASME que ainda não estavam em
conteudo/normas.json — lido por ferramentas/gerar_docs.py. Mesmo formato de FICHAS em gerar_docs.py.

Uma entrada por código. Títulos/edições lidos na capa/prefácio. Os PDFs da série A112 e as ASME 3287/3977.1 são escaneados
(IHS 2004; só a marca d'água como texto) → cópia OCR em referencias/ocr/ASME-<cod>-<ano>.pdf (Tesseract eng, mesmas páginas;
mapa em referencias/ocr/_origem.json). Descartes em EXCLUIDOS.
"""

OCR = "referencias/ocr"
T = "T:/ENG/Literature/00 - Miscellaneous/1 - NORMAS"


def doc(id_, arq, titulo, edicao, escopo="", orgao="ASME"):
    return {"id": id_, "arq": arq, "titulo": titulo, "edicao": edicao, "escopo": escopo, "orgao": orgao}


EXCLUIDOS = {
    "ASME BPVC I/II/V/VIII-1/VIII-2 ed. 2013": "edições mais novas das seções já importadas em 2007/2019 (não trocadas, como no bloco A)",
    "ASME BPVC IX 2001/2004/2010/2013 (partes avulsas)": "já temos ASME-IX-2007; 2013 é edição mais nova (não trocada); 2001/2004/2010 superadas",
    "ASME BPVC II-D tabelas .xls (2007)": "planilhas, não PDF; II-D 2019 já importada",
    "ASME BPVC II 2007 — preliminares/apêndices (parte A, B, C) e summary of changes": "comitês, lista de specs e interpretações; specs avulsas já importadas",
    "ASME SA-195 (arquivo A195.pdf)": "o arquivo é a SA-202 (já importada)",
    "ASME SB-494 (arquivo B494.pdf)": "o arquivo é a SA-494 (já importada)",
    "ASME SA/AS 1548, SA/EN 10028-3, SA/CSA G40.21, SA/JIS G3118, SF-568M": "já importadas",
    "ASME B16.5a-1998": "adenda de edição superada (temos B16.5-2017)",
    "ASME B36.10 (arquivo ASME B36.10.pdf = B36.10M-2004)": "edição mais nova da ASME-B36.10M (temos 2000 escaneada; não trocada)",
    "ASME A112.36": "arquivo não abre (0 páginas)",
}


FICHAS = [
    {"id": "asme-acervo-hidrossanitario", "titulo": "ASME A112 — instalações hidrossanitárias: aparelhos, metais, ralos, caixas de gordura e proteção contra refluxo", "categoria": "Outros", "agrupar": "documento",
     "resumo": "Tabelas e figuras recortadas das normas ASME A112 (29; cópias escaneadas com OCR).",
     "docs": [
         doc("ASME-A112.1.2", f"{OCR}/ASME-A112.1.2-1991.pdf", "Air Gaps in Plumbing Systems", "1991"),
         doc("ASME-A112.1.3", f"{OCR}/ASME-A112.1.3-2000.pdf", "Air Gap Fittings for Use With Plumbing Fixtures, Appliances, and Appurtenances", "2000"),
         doc("ASME-A112.4.1", f"{OCR}/ASME-A112.4.1-1993.pdf", "Water Heater Relief Valve Drain Tubes", "1993"),
         doc("ASME-A112.4.3", f"{OCR}/ASME-A112.4.3-1999.pdf", "Plastic Fittings for Connecting Water Closets to the Sanitary Drainage System", "1999"),
         doc("ASME-A112.14.1", f"{OCR}/ASME-A112.14.1-2003.pdf", "Backwater Valves", "2003"),
         doc("ASME-A112.14.3", f"{OCR}/ASME-A112.14.3-2000.pdf", "Grease Interceptors", "2000"),
         doc("ASME-A112.14.4", f"{OCR}/ASME-A112.14.4-2001.pdf", "Grease Removal Devices", "2001"),
         doc("ASME-A112.18.1", f"{OCR}/ASME-A112.18.1-2003.pdf", "Plumbing Fixture Fittings", "2003"),
         doc("ASME-A112.18.2", f"{OCR}/ASME-A112.18.2-2002.pdf", "Plumbing Waste Fittings", "2002"),
         doc("ASME-A112.18.3", f"{OCR}/ASME-A112.18.3-2002.pdf", "Performance Requirements for Backflow Protection Devices and Systems in Plumbing Fixture Fittings", "2002"),
         doc("ASME-A112.18.6", f"{OCR}/ASME-A112.18.6-2003.pdf", "Flexible Water Connectors", "2003"),
         doc("ASME-A112.18.7", f"{OCR}/ASME-A112.18.7-1999.pdf", "Deck Mounted Bath/Shower Transfer Valves With Integral Backflow Protection", "1999"),
         doc("ASME-A112.19.1M", f"{OCR}/ASME-A112.19.1M-1994.pdf", "Enameled Cast Iron Plumbing Fixtures", "1994 (com suplemento 2-2000)"),
         doc("ASME-A112.19.2M", f"{OCR}/ASME-A112.19.2M-1998.pdf", "Vitreous China Plumbing Fixtures", "1998 (com suplemento 1-2000)"),
         doc("ASME-A112.19.3", f"{OCR}/ASME-A112.19.3-2002.pdf", "Stainless Steel Plumbing Fixtures (Designed for Residential Use)", "2000 (com suplemento 1-2002)"),
         doc("ASME-A112.19.4M", f"{OCR}/ASME-A112.19.4.pdf", "Porcelain Enameled Formed Steel Plumbing Fixtures", "1994 (aviso de adoção DoD)"),
         doc("ASME-A112.19.5", f"{OCR}/ASME-A112.19.5.pdf", "Trim for Water-Closet Bowls, Tanks, and Urinals", "1979 (aviso de adoção DoD 1994)"),
         doc("ASME-A112.19.6", f"{OCR}/ASME-A112.19.6-1995.pdf", "Hydraulic Performance Requirements for Water Closets and Urinals", "1995"),
         doc("ASME-A112.19.7M", f"{OCR}/ASME-A112.19.7M-1995.pdf", "Whirlpool Bathtub Appliances", "1995"),
         doc("ASME-A112.19.8M", f"{OCR}/ASME-A112.19.8M-1987.pdf", "Suction Fittings for Use in Swimming Pools, Wading Pools, Spas, Hot Tubs, and Whirlpool Bathtub Appliances", "1987"),
         doc("ASME-A112.19.9M", f"{OCR}/ASME-A112.19.9M-2002.pdf", "Non-Vitreous Ceramic Plumbing Fixtures", "1991 (com suplemento 1-2002)"),
         doc("ASME-A112.19.10", f"{OCR}/ASME-A112.19.10-2003.pdf", "Dual Flush Devices for Water Closets", "2003"),
         doc("ASME-A112.19.12", f"{OCR}/ASME-A112.19.12-2000.pdf", "Wall Mounted, Pedestal Mounted, Adjustable and Pivoting Lavatory and Sink Carrier Systems", "2000"),
         doc("ASME-A112.19.13", f"{OCR}/ASME-A112.19.13-2001.pdf", "Electrohydraulic Water Closets", "2001"),
         doc("ASME-A112.19.14", f"{OCR}/ASME-A112.19.14-2001.pdf", "Six-Liter Water Closets Equipped With a Dual Flushing Device", "2001 (com suplemento 1-2003)"),
         doc("ASME-A112.19.15", f"{OCR}/ASME-A112.19.15-2001.pdf", "Bathtubs/Whirlpool Bathtubs With Pressure Sealed Doors", "2001 (com errata)"),
         doc("ASME-A112.19.17", f"{OCR}/ASME-A112.19.17-2002.pdf", "Manufactured Safety Vacuum Release Systems (SVRS) for Residential and Commercial Swimming Pool, Spa, Hot Tub, and Wading Pool Suction Systems", "2002"),
         doc("ASME-A112.21.2M", f"{OCR}/ASME-A112.21.2M.1-1983.pdf", "Roof Drains", "1983"),
         doc("ASME-A112.21.3M", f"{OCR}/ASME-A112.21.3M.pdf", "Hydrants for Utility and Maintenance Use", "1985"),
     ]},
    {"id": "asme-acervo-tubulacao", "titulo": "ASME — tubulação de potência, conexões de ferro maleável, tubo inox e fundido cinzento", "categoria": "Tubulação", "agrupar": "documento",
     "resumo": "Tabelas e figuras recortadas das normas ASME (5): B31.1, B16.3, B16.39, B36.19M, SA-278.",
     "docs": [
         doc("ASME-B31.1", f"{T}/Ansi-Asme/ASME B31.1 - 2012.pdf", "Power Piping", "2012"),
         doc("ASME-B16.3", f"{T}/Ansi-Asme/ASME B16.3 - 2011.pdf", "Malleable Iron Threaded Fittings, Classes 150 and 300", "2011"),
         doc("ASME-B16.39", f"{T}/Ansi-Asme/ASME B16.39 - 2009.pdf", "Malleable Iron Threaded Pipe Unions, Classes 150, 250, and 300", "2009"),
         doc("ASME-B36.19M", f"{T}/ASME/ASME B36.19M - 2004.pdf", "Stainless Steel Pipe", "2004"),
         doc("ASME-SA-278", f"{T}/Ansi-Asme/ASME Sec II - 2007/SECTION II PART A/A278.pdf", "SA-278 — Specification for Gray Iron Castings for Pressure-Containing Parts for Temperatures up to 650°F", "2007 (BPVC Seção II, Parte A)"),
     ]},
    {"id": "asme-acervo-maquinas-ensaios", "titulo": "ASME — turbinas a gás, desempenho de usinas, empilhadeiras e verificação de modelos computacionais", "categoria": "Outros", "agrupar": "documento",
     "resumo": "Tabelas e figuras recortadas das normas ASME (5): PTC 22, PTC 46, 3977-1, 3287, V&V 10.",
     "docs": [
         doc("ASME-PTC-22", f"{T}/Ansi-Asme/ASME PTC 22 - 2005.pdf", "Performance Test Code on Gas Turbines", "2005"),
         doc("ASME-PTC-46", f"{T}/Ansi-Asme/ASME PTC 46 - 1996.pdf", "Performance Test Code on Overall Plant Performance", "1996"),
         doc("ASME-3977-1", f"{OCR}/ASME-3977.1-2000.pdf", "Gas Turbines: Procurement — Part 1: General Introduction and Definitions (idêntica à ISO 3977-1:1997)", "2000"),
         doc("ASME-3287", f"{OCR}/ASME-3287-2001.pdf", "Powered Industrial Trucks: Symbols for Operator Controls and Other Displays (idêntica à ISO 3287:1999)", "2001"),
         doc("ASME-VV-10", "T:/ENG/Literature/01 - Books/asme-vampv-10-2006.pdf", "Guide for Verification and Validation in Computational Solid Mechanics (V&V 10)", "2006"),
     ]},
    {"id": "asme-acervo-pcc2", "titulo": "ASME PCC-2 (2011) — reparo de equipamentos de pressão e tubulação", "categoria": "Tubulação e flanges", "agrupar": "documento",
     "resumo": "Tabelas e figuras recortadas da ASME PCC-2-2011 (edição completa; a PCC-2-2022 do acervo tem só o sumário): reparos por solda, "
               "mecânicos e não metálicos, ensaios e teste de pressão (energia armazenada e distância segura do teste pneumático).",
     "docs": [
         doc("ASME-PCC-2-2011", f"{T}/Ansi-Asme/ASME PCC-2 - 2011.pdf", "Repair of Pressure Equipment and Piping (revisão da PCC-2-2008)", "2011"),
     ]},
]
