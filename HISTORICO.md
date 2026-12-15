# Projeto Uva — histórico detalhado (diário de trabalho, 08/out a 15/dez/2026)

Movido do CLAUDE.md em 30/out/2026. Estado atual e próximos passos: ver CLAUDE.md.

## Situação e próximos passos
Feito (08/out/2026):
- Estrutura, build/validação, site com busca (sinônimos PT/EN), filtro por norma, links PDF#página.
- 4 fichas, ~300 valores, todas revisadas pelo `revisor-fichas` contra o PDF e corrigidas:
  `escada-degraus` (+ calculadora `escada`), `escada-marinheiro` (+ calculadora `escada-marinheiro`, perfis NR-12/NR-18/ABS + perfis de cliente, hoje só na camada local),
  `guarda-corpo`, `passarela-plataforma-rampa`.
- Padrões de desenho de um cliente (guarda-corpo, escada de degraus, escada marinheiro) também usados — desde 07/dez/2026 só na
  camada local (conteudo/fichas_local/, normas_local.json).
- 09/out/2026: ASTM F1166-07 e ISO 14122-2:2016 (de `referencias/`) incorporadas às 4 fichas de acesso → 487 valores, 10 normas.
  Tudo revisado pelo `revisor-fichas` (incl. o desenho de escada do cliente) e corrigido. Chave de calculadora nova: `espelhos_lance` (máx. espelhos por lance).
  Erros da própria F1166 anotados nas notas: 11.2.2 "less than 544 kg"; 11.13.4.1 "985 mm (38 in.)"; Fig. 90 "15.2 m min."; Fig. 96 "3660 mm (120 in)".
- Busca também em documentos: `build.py` junta `conteudo/referencias.json` (e `catalogo.json`, quando existir) em `dados.js` → lista "Documentos no acervo" com link para o arquivo (sem valores).

Campo opcional de requisito usado pelas calculadoras: `"calc": ["perfil:chave"]` (ex. `"nr12-ce:h"`), com nomes de perfil em `calculadora_perfis` na ficha.

Referências (`referencias/`, 09/out/2026): 30 zips íntegros; 1216 documentos únicos extraídos em `referencias/extraido/<ORGAO>/`
(duplicatas: os 2 zips NORSOK e os 2 zips ASME BPVC 2007 são idênticos; manifesto em `_manifesto.json`). 131 PDFs sem texto (precisam OCR).
Reexecutar: `python -P ferramentas/extrair_referencias.py` e `python -P ferramentas/inventariar_referencias.py`.
Fontes NOVAS prioritárias (texto extraível, página física):
- Acessos: ASTM F1166-07 (`ASTM/astm-f1166pdf-2.pdf`: escadas p92–99, rampas p101, vertical p102–107, guarda-corpo p108–110, passarelas p111, plataformas p114);
  ISO 14122-2:2016 (`BS/bs-en-iso-14122-2-2016.pdf`, p12–18); NBR 14718:2019 guarda-corpo edificação (p12–19); NBR 15708-2:2020 guarda-corpo PRFV (p8–13);
  NR-35 2025 Anexo III escadas (`NR/nr-35-atualizada-2025.pdf` p16–19); DNV-OS-C101 cargas de passarela (p26); API RP 2A 11.1.5 tolerâncias (p103).
- Escaneadas (OCR antes): ISO 14122-3:2001 (escadas/guarda-corpo), ISO 14122-2:2001, NBR 15708-3:2014 (grating).
- Outros temas: ASME B16.5 2017, B16.47, NORSOK L-005 (flanges); ASME B31.3 2018; ISO 13920:2023; DNV 2.7-1 / ST-E271 / ASME B30.x (içamento); ISO 898/4014/4032, ASME B18.2.x, ISO 16047 (parafusos/torque).
- Não existem nos zips: ISO 14122-1/4, NBR 9077, NBR 9050, NORSOK S-002/C-002.

Backlog:
- Recortar as figuras do ABS; perfil ASTM F1166 nas calculadoras (opcional).
- Ficha `flange-asme-b16-5` (09/out/2026): 14 tabelas dim./furação (classes 150–2500) + 4 tabelas P–T (grupos 1.1, 2.2, 2.3, 2.8),
  geradas por `ferramentas/extrair_b165.py` (sem argumento = só verifica; `--gravar` = reescreve o campo `tabelas`), conferidas mm × pol (2.987 valores).
  9 divergências são da própria norma (T ~1 mm; Tabela 14 NPS 22 Ah = 22.0). Ø de furo/parafuso ficam em polegadas, como na norma.
- 13/out/2026: fichas `icamento-unidade-portatil` (DNV-ST-E273/E271, NORSOK R-002 Anexo F/J, H205) e `lingadas-acessorios`
  (ASME B30.26/B30.10, NBR 15637-1, 15516-1/2, 13543, 11900-2/4, 6327, IMCA M179) revisadas pelo `revisor-fichas`: nenhum valor errado;
  itens/páginas, notas de conflito e algumas omissões corrigidos → 836 requisitos.
  Omissões FECHADAS em 26/out (+16 req. içamento, Tab. F.6 RDAF; +4 req. e Tab. 4 NBR 15516-1 em lingadas) — eram em `icamento-unidade-portatil`: bolsas de empilhadeira (E273 3.9.3/Tab. 3-6 p45; E271 4.4.6 p31), proteção superior
  (E271 4.1.4 p25–26), defletores ≤ 35°, vento 1,0 kN/m² e amarração (E273 3.7 p42–43), empilhamento/deck intermediário (E271 4.4.2–4.4.3),
  teste 1,6(R+S)g (E271 4.6.5 p38), Charpy de componentes (E271 8.4 p56; NORSOK F.7.2.4.5–6), RDAF/Tab. F.6 (NORSOK F.7.6 p187),
  munhão 1,3D (H205 5.1.4.7 p35). Em `lingadas-acessorios`: ensaios NBR 11900-2 5.1–5.3, Tab. 4 fatores de prova NBR 15516-1 (p19).
- 13/out/2026: integração de `referencias/` por prioridade. Feito: NBR 14718:2019 (+62 req., Tab. 1, 7 fig.) e NBR 15708-2:2015
  (+59 req., Tab. 1–2, 5 fig.; não há edição 2020 — o "2020" é a data de impressão) em `guarda-corpo`, ambas revisadas e corrigidas.
  NBR 15708-1:2014 (materiais/Barcol/tolerâncias do PRFV) não existe no acervo. Recortes a refazer (estético): fig8-fig9 da 14718, fig4 da 15708-2.
  NR-35 2025 (Portaria 1.860/2025; Anexo III em vigor 02/01/2026) nas 4 fichas de acesso + ficha NOVA `escada-portatil`
  (NR-35/NR-18/NR-34, 70 req.), revisadas e corrigidas → 8 fichas, 1067 req., 32 normas. Sugestão futura: ficha `ancoragem-linha-de-vida`
  (NR-35 Anexos I e II). Faltam na escada-portatil as definições "meio de acesso"/"posto de trabalho" (Glossário NR-35 p21).
  DNV-OS-C101 (Jul/2024 amd. Jul/2025; cargas de convés em t/m², γf, espessuras mín., S/200; comparação com a 2019) nas 4 fichas
  de acesso (+33 req.), revisada e corrigida → 1100 req., 33 normas. A C101 não dá carga de guarda-corpo (remete à ICLL / DNV-RU-SHIP
  Pt.3 Ch.11) — DNV-OS-C102 (FPSO) não está no acervo.
  API RP 2A 22ª ed. (2014; seção 11 da 21ª = 14 da 22ª) → ficha NOVA `tolerancias-fabricacao-estrutural` (83 req., 6 tab., 3 fig.;
  categoria "Estruturas e fabricação") — revisada em 14/out sem agente: script confere todo nº de requisito/tabela
  contra o texto da página citada (`ferramentas/conferir.py <ficha> <norma>`); Fig. 14.1 e Eq. 9.1 conferidas na imagem; 14.1.5.x conferido à mão. Nenhum erro. → 9 fichas, 1183 req., 34 normas.
  Usuário pediu (13/out/2026): NÃO usar agentes, economizar créditos.
  14/out/2026 (sem agentes): Tesseract 5.4 instalado (winget, eng+por). OCR em referencias/ocr/: ISO-14122-3-2001, ISO-14122-2-2001,
  NBR-15708-3-2014. ISO 14122-3:2001 → escada-degraus (+28 req., Tab. 1 step ladder) e guarda-corpo (+11); superada pela 2016 (fora do acervo).
  ISO 14122-2:2001 não incorporada (a 2016 já está). NBR 15708-3 → ficha NOVA `grating-piso-grade` (26 req., Tab. 1 e A.1).
  Pontos de OCR duvidoso (≤/≥, expoentes, tabelas) conferidos na imagem. → 10 fichas, 1248 req., 36 normas.
  14/out/2026: FOCO em referencias/ (pedido do usuário; flange e outros temas depois). Triagem: 24 incorporadas, 25 cobertas por
  outra cópia, 82 superadas, 98 sem texto, 231 fora de escopo, 756 pendentes (406 prioridade 1: solda 166, tubulação 97, parafusos 72,
  tolerâncias 55, pintura 32, flange 29, NRs 25, estrutura 18, içamento 13). Caminho escolhido: 1º índice automático de títulos por
  página (busca do site → "Nas normas do acervo", abre PDF#page) para TODOS — FEITO: 976 docs, 128 mil títulos, 6,7 MB; 2º extração de valores à mão nos prioritários, por lote.
  Lote 1 (içamento) FEITO 14/out: ISO 3266 (eyebolts, Tab. 2 e 4) + ASME B30.20 (balancim/BTH-1, ensaio 125 %) + API 9A (só
  tolerância de Ø — ed. 1995) em `lingadas-acessorios`; ASME B30.7 → ficha NOVA `guincho`. DNV 2.7-1/2.7-3 = edições antigas da E271/E273.
  Ficaram p/ ficha futura "guindaste/ponte rolante": NBR 8400, DNV 2-22, ABS Lifting Appliances 2021, API 8C. → 11 fichas, 1298 req., 40 normas.
  Lote 2 FEITO 14/out: ficha NOVA `ancoragem-linha-de-vida` (35 req.): NR-35 (copiados da escada-marinheiro), NBR 16325-2:2014 (tipo C,
  12 kN, ZLQ Anexo C), NBR 14628:2010 (retrátil 6 kN / 2 m), ANSI Z359.14-2021 (8 kN máx./6 kN médio). → 12 fichas, 1333 req., 43 normas.
  Lote 3 14/out: ABS Ergonomic 2021 já coberto (125 valores, cópia de T:); NR-37 trocada para a edição 2023 de referencias/ (inclui
  Portaria 4.219/2022; mesmas páginas/itens). ABS HFE Guidance 2014 e IOGP 454 = guias de processo (poucos valores) — não incorporados.
  Candidato: ficha de habitabilidade/plataforma (NR-37: pé-direito 2,40/2,20 m, 3,60 m²/pessoa, sanitários, 150 lux, extintores 1×1 m).
  Lote solda 14/out: ficha NOVA `solda-estrutural` (AWS D1.1:2020, 31 req.: pré-aquecimento Tab. 5.8, filete mín. Tab. 7.7, tolerâncias 7.21/7.22,
  perfis Tab. 7.9, aceitação visual Tab. 8.1 — tabelas são IMAGEM no PDF, conferidas renderizando; texto OCR numera "1.21" = 7.21).
  ISO 13920:2023 (Tab. 1–3) em `tolerancias-fabricacao-estrutural`. → 13 fichas, 1370 req., 45 normas.
  Resto de "solda" = partes avulsas ASME VIII Div.1 (UW, UCS, apêndices) e Sec. V/IX → lote "vaso de pressão" futuro; B16.25 → lote tubulação.
  Lote tubulação 14–15/out: ficha NOVA `tubulacao-processo` (categoria "Tubulação e flanges", consulta por NPS):
  ASME B36.10M-2000 (escaneada; Tab. 1 por OCR validada mm × pol → 44 tabelas por NPS), ASME B16.25-2022 (chanfros, Figs. 2-1/3.1-1/3.1-2/3.2-2/3.2-3,
  Tab. 3.3-1 → 36 tabelas por NPS com o MESMO rótulo de linha das B36.10M, para a consulta mostrar tubo + extremidade juntos; C conferido pela eq. 4.2;
  erros da própria norma anotados na nota de cada tabela), ASME B31.3-2018 (59 req.: preparação/alinhamento, pré-aquec. Tab. 330.1.1, TTAT Tab. 331.1.1,
  exame 341.4, aceitação Tab. 341.3.2, MT/PT/UT, testes 345; a 2020 do acervo é sem texto), API RP 14E 1991 (velocidades, erosional, Tab. 2.1/2.3).
  conferir.py: só faltas explicadas (OCR S/5, figura, conversões). → 14 fichas, 1468 req., 49 normas.
  Pendentes p/ tubulação: B16.9 (conexões), B16.11 (OCR), B36.19M (inox, não está no acervo), B31.3 projeto (eq. 304.1.2, Tab. 302.3.4 Ej / A-1),
  NR-13 (tubulações), API 5L, B31.4/B31.8, DNV-OS-F101.
  Lote parafusos 19/out: ficha NOVA `parafusos-porcas-arruelas` (categoria "Parafusos e fixação", consulta por ROSCA: "M12", "1/2"…; 31 req., 17 tab.):
  ISO 898-1:2013 (Tab. 3 props; Tab. 4/5 Fm/Fp M3–M39 validadas As × tensão), 898-2:2012 (Tab. 1/2/4), 3506-1:2009 (inox, Tab. 2–4),
  ISO 4017/4032/4033 (dimensões, extrator de "runs" por coluna), arruelas ISO 7089 (escaneada)/7091/7093-1 lidas da IMAGEM,
  ASME SA-193 Tab. 2, SA-194 Tab. 3/6, SA-325 Tab. 3–5, B18.2.6 Tab. 1, ISO 16047 (K, µtot), VIII-1 Ap. S (S = 45 000/√d). → 15 fichas, 1499 req., 64 normas.
  Nenhuma norma do acervo traz torque de aperto tabelado (nota de atenção na ficha). Pendentes: ISO 261/724 (passos — já nas tabelas),
  SA-320 (L7), SA-354/449/540, B18.2.1/2.2 (polegada), B18.2.6 porcas/arruelas estruturais, ISO 4759 (tolerâncias), 4042/10683 (revestimentos),
  DIN avulsas sem texto (931/933/934/912 — OCR), ISO 4014/4762/8765 (sem texto).
  Próximos lotes: tolerâncias 54, pintura 30, flange 29 (+ resto de tubulação e parafusos acima).
  23/out: SITE reorganizado — ficha em ABAS (Consulta rápida | Requisitos | Tabelas | Figuras | Notas; fichas com consulta-tabela abrem na Consulta);
  grupos de requisitos recolhíveis (1º aberto; busca abre os grupos com achados), filtro local "Filtrar nesta ficha", Expandir/Recolher tudo,
  figuras em miniatura DENTRO do grupo (campo "grupo" da figura ou "Fig. N" citado no item/nota), tabelas agrupadas por norma com filtro, zoom com legenda.
  +26 figuras: B31.3 (328.3.2, 328.4.2, 328.4.3, 328.5.2A/B/C, 341.3.2), AWS D1.1 (7.3, 7.4 A–F), ISO 4017/4032/7089, B18.2.6 Tab. 1,
  ISO 898-1 (Tab. 20, Fig. 11), NBR 16325-2 (Fig. 3, 8, C.1), Z359.14 Fig. B2, B30.7 Fig. 7-0.2, NBR 15708-3 (Fig. 1, 2, 3, B.1). Todas as figuras têm grupo.
  Sem figuras ainda: escada-portatil (NR-35/18/34 não têm desenhos no acervo). Verificação de figura×grupo: `node ferramentas/figuras_grupo.js` (mesma regra do app.js).
  Lote flange 23–26/out: ficha `flange-asme-b16-5` vira "Flanges ASME B16.5 e B16.47, juntas e flange compacto" (95 req., 80 tab., 7 fig.).
  Consulta com 3 filtros em CASCATA (app.js): Norma/série (ASME B16.5 | B16.47 Série A | Série B | NORSOK L-005) → Classe → NPS;
  chave das tabelas = {"serie", "classe"} (extrair_b165.py agora grava "serie" e preserva tabelas de outras normas).
  ASME B16.47-1996 + Addenda a-1998 (ESCANEADA, pol): Tab. 5–15 lidas por `ferramentas/ocr_celulas.py` (OCR célula a célula: grade por
  traço contínuo, bordas virtuais, Tesseract psm 7 só dígitos) + validação (furos múltiplos de 4, O>BC>R, X>A, monotonia, 2ª leitura a 300 dpi)
  + imagem; Ø parafuso = furo − 1/8. Rating 1.1 da pág. do Addenda (p14; corrige 850–1000 °F). B16.20-2012 (espiralada Tab. 9–14 por classe,
  RTJ Tab. 4), B16.21-2016 (Tab. 4, 5, 7, 8), NORSOK L-005 2006 (Tab. 2–6, A.1–A.6 WN, Tab. 8 TORQUE µ=0,12 — único torque tabelado do acervo).
  → 15 fichas, 1544 req., 68 normas. Pendentes flange: MSS SP-44, API TR 6AF, B16.36, B16.1, ratings B16.47 de outros grupos (p15–18, 46–62).
  Lote tolerâncias 26/out: ficha NOVA `tolerancias-gerais-ajustes` (19 req., 28 tab., 2 fig.; consulta Tabela → Ajuste → Faixa):
  NBR ISO 2768-1/-2:2001 (Tab. 1–3 / 1–4; simetria com células mescladas conferida na imagem), NBR 6158:1995 (Tab. 1 IT1–IT18 até 3150 mm;
  Tab. 2 afastamentos fundamentais c…s até 500 mm LIDOS DA IMAGEM; 16 ajustes furo-base calculados pela regra da norma ei = es − IT,
  g6 conferido 12/12 com a Tab. 30), ISO 9013:2017 (Tab. 4–8, A.1, Fig. 12 e A.1). → 16 fichas, 1563 req., 72 normas.
  Pendentes: NBR 6409/14646 (GD&T — símbolos), ISO 1302/NBR 4287 (rugosidade), furos não-H (Tab. 3) e eixos j/js/t…zc, ISO 286 2010 (OCR).
  Lote perfis 26/out: ficha NOVA `perfis-laminados` (14 req., 7 tab., 2 fig.; consulta Série → Perfil): DIN 1025-2 HEB 100–1000, DIN 1025-3 HEA
  100–1000 (lida da IMAGEM, OCR ruim), DIN 1025-1 I 80–550 (tabela girada: ROT=270 no ocr_celulas.py; anotação vermelha no PDF tapa linhas 120–160
  → lidas da imagem) — 68 perfis, TODAS as linhas validadas pela física (m = 0,785A, Wx = 2Ix/h, ix = √(Ix/A), Wy, iy, sx = Ix/Sx, A pela geometria
  nos de mesa paralela). EN 10034 (Tab. 1–3, massa ±4 %, comprimento), NBR 7007 (MR 250, AR 350…, CE ≤ 0,55). → 17 fichas, 1577 req., 77 normas.
  ocr_celulas.py: env WL (whitelist; use "0123456789, " p/ decimais com vírgula), DPI, ROT, VFRAC, LIM. Faltam: IPE/IPBv, W, cantoneiras/U (não há no acervo).
  Lote içamento (lacunas) 26/out: E273 3.7.2–3.7.3 (transporte FH = MGW·g, FV 1,3/0,7, vento 1,0 kN/m², lashing 1,3) e 3.9.3/Tab. 3-6; E271 4.1.4, 4.4.2 (FT = 0,5Pψg),
  4.4.3, 4.4.4, 4.4.6, 4.6.5 (1,6(R+S)g), 8.4; NORSOK F.7.2.4.5–6, F.7.6 RDAF (√ confirmada pela Tab. F.6); H205 5.1.4.7; NBR 11900-2 5.1–5.3, 6.2. → 1597 req.
  Lote vaso de pressão 26/out: ficha NOVA `vaso-pressao-asme-viii` (21 req., 3 tab.): ASME VIII-1 2001+A02 partes UG (UG-16, 27, 28, 32, 80, 99, 100, 125),
  UW (UW-11, 12, 13, 33, 35 — tabelas lidas da imagem), UCS (Tab. UCS-56). → 18 fichas, 1618 req., 80 normas. Pendentes: UCS-66 (MDMT), UG-37 (reforço de aberturas),
  UHA, apêndices (2 flanges, 13 retangulares), Sec. V/IX.
  Lote NR-13 26/out: ficha NOVA `nr-13-caldeiras-vasos` (94 req., 4 tab., 2 fig.): NR-13 redação 2018 + Portaria SEPRT 915/2019 (enquadramento, categorias
  de caldeira A/B e vaso I–V, dispositivos, placa/prontuário, instalação, Anexo I capacitação, prazos de inspeção com/sem SPIE, SIS/SGC, tubulações, tanques,
  glossário + tabela SIL) e Perguntas e Respostas MTE fev/2019 (id `NR-13-PR`). A NR-13 2018 do acervo = superada. → 19 fichas, 1712 req., 82 normas.
  Lote materiais 1 (26/out): ficha NOVA `materiais-asme-ii-d` (categoria "Materiais"; consulta Tabela → Especificação → Grau/classe/espessura·forma):
  ASME II-D 2019 MÉTRICO (`referencias/extraido/ASME/ASME SECTION II PART D 2019 ... METRIC.pdf`, 1262 págs.) — Tab. 1A (1613 linhas, p74–217),
  1B (1355, p222–345), 3 parafusos (237, p464–487) → 284 tabelas por spec + 3 tabelas de notas (G/H/S/T/W, textos em inglês); 14 req. (Ap. Obrig. 1
  critérios ST/3,5 e 2/3 SY, ×0,85 com costura, 0,9 SYRY inox; Ap. 2 parafusos ST/4, ST/5; notas gerais). Gerado por `ferramentas/extrair_iid.py --gravar`
  (palavras → linha pelo nº de linha mais próximo; ident. por x do cabeçalho; props por regex; S por temperatura). Na Tab. 3 de 2019 os cabeçalhos
  estão DESLOCADOS (sob "Size" vem o UNS etc.) — tratado no CFG. Validação: Su > Sy, S40 ≤ critério, S não cresce (só SA-268 TP409 cresce — está
  assim na norma, nota de atenção), todo código de nota tem texto, SA-516 70 conferido na imagem. dados.js 2,0 → 4,4 MB. → 20 fichas, 1726 req., 83 normas.
  Lote materiais 2 (26/out): + Tab. U (Su × T, 2199 linhas, p618–717) e Y-1 (Sy × T, 2245 linhas, p720–923) na mesma ficha (consulta "U —"/"Y-1 —";
  em U, como na Tab. 3, os cabeçalhos estão deslocados; em Y-1 forma/spec/grau ficam ~12 pt à esquerda do cabeçalho; linha com VÍRGULA decimal na
  pág. 858) → 798 tabelas. Conferência linha a linha: os 126 313 valores S/Su/Sy aparecem na página citada da própria linha (conferir.py não serve
  aqui — ele olha só a página da tabela). Ficha NOVA `propriedades-fisicas-asme-ii-d` (`ferramentas/extrair_iid_fis.py --gravar`): TE-1…TE-5
  (A/B/C por grupo; validado C ≈ B·(T−20)/1000 em 1 323 linhas — 6 divergências são da norma, nota), TCD (63 grupos), TM-1…TM-5, PRD (114),
  notas com a composição de cada grupo; 12 req. → 21 fichas, 1742 req., 83 normas; dados.js 6,9 MB. CSS: label[hidden] some e select não estoura.
  Faltam na Parte D: 2A/2B/4/5A/5B (Sm, Div. 2 / Sec. III), Y-2, cartas de pressão externa (CS-1… e tabelas A×B p1047–1099), apêndices.
  Lote materiais 3 (26/out): Partes A/B/C 2007 (348 especificações SA/SB/SFA) → 3 fichas NOVAS `especificacoes-asme-ii-a|b|c` geradas por
  `ferramentas/gerar_asme_ii.py [A B C] --gravar` (~1 min): por spec = grupo com título, "Identical with ASTM…", escopo 1.1 e TODAS as tabelas
  (2 267) recortadas em IMAGEM 1 bit 150 dpi (`assets/figuras/asme-ii/<a|b|c>/`, 23 MB) — SEM transcrição; o texto da tabela vai na nota
  só para a busca. Localizador `ferramentas/tabelas_asme_ii.py` (corpo 10 pt × tabela ≤ 9 pt; título "TABLE N"; largura pela regra
  horizontal; tabela de lado → página inteira girada 90°; 2 tabelas lado a lado → coluna). Cada spec = norma `ASME-SA-106`, `ASME-SB-…`,
  `ASME-SFA-5.1` em normas.json (422 normas). 25 specs sem "TABLE" (requisitos no texto) têm aviso "abrir o PDF". app.js: >12 normas → chips
  recolhidos. Triagem: 411 incorporadas / 877 relevantes (47 % dos docs, 26 % das págs.). dados.js 10 MB.
  Pendentes (370): sem assunto 63, solda 40, parafusos 39, offshore/naval 27 (4 289 págs., ABS/DNV), materiais 24, elétrica 19, tolerâncias 18,
  tubulação 17, NR 14, flange 14, vaso 14 (Sec. VIII D1/D2/D3 2007, I, V, IX), hidráulica 14. Por órgão: ASME 144, ABNT 58, ISO 50, API 27.
  Screenshot headless com "?q=" sai em branco (artefato do scroll suave) — conferir pelo --dump-dom.
  BLOCO ASME FECHADO (26/out): 0 pendentes ASME (421 incorporadas, 67 superadas, 31 cópias, 228 fora de escopo).
  `ferramentas/recortes.py` (genérico: corpo = moda das linhas de PROSA, sem rodapé 5 pt; "TABLE/Table/FIG./Figure" em negrito
  ou maiúsculas — citação no texto não conta; Seção IX "QW-451.1"+título; tabela termina em prosa/parágrafo em negrito; figura =
  desenhos/imagens entre legenda e próxima prosa na coluna do título completo, senão PÁGINA INTEIRA; página de lado girada, exceto
  se o PDF já tem /Rotate 90; texto quebrado 0,1 pt → página inteira; cópia OCR sem negrito aceita "Table 15"+título) e
  `ferramentas/gerar_docs.py [ficha] --gravar` (config FICHAS no topo; grupos por prefixo UG-/QW-/Apêndice N ou por documento;
  imagens 1 bit em assets/figuras/docs/<ficha>/) → 11 fichas NOVAS: asme-viii-1-2007 (348), asme-viii-2-2007 (498, +Ap. 4 OCR),
  asme-viii-3-2007 (125), asme-i-2007 (114), asme-ix-2007 (126), asme-x-2007 (76), asme-v-2007 (391, + 40 artigos SE/SD/SA/SB),
  asme-b16-conexoes-valvulas (242: B16.1/9/10/11/34/36/48), asme-b1-b18-roscas-fixadores (335), asme-b31-dutos (82: B31.4 OCR, B31.8),
  asme-outros (360: Y14.5, P30.1; PCC-2 do acervo = só sumário). OCR (referencias/ocr/, 570 MB) de B16.11, B16.34-2009, B31.4-2019
  (texto original ilegível), B1.20.1, B1.5, B1.8, B18.2.2, B18.2.3.7M, B18.2.4.1M, B18.3-2012, B18.3.1M, VIII-2 Ap. 4.
  ocr.py: página CINZA, mas o OCR roda em RGB (pdfocr_tobytes com pixmap de 1 canal grava camada de texto VAZIA) e a imagem
  embutida é trocada pela cinza. Triagem: SUPERADAS_ARQ (VIII-1 2001 em partes → VIII D1 2007; II-D 2007 → 2019), FORA_ARQ
  (SUMMARY/INTRODUCTION), COPIAS_ARQ, OCR_ARQ. Caminhos em normas.json sempre com "/" (glob do Windows devolve "\").
  2 agentes (a pedido do usuário): um achou a causa do OCR vazio; outro auditou 60 recortes → correções (VIII-2: tabelas curtas
  116/190 → 21/287; páginas inteiras 143 → 59; Y14.5 de cabeça para baixo; colunas). → 35 fichas, 7134 req., 490 normas,
  dados.js 12,5 MB, figuras 74 MB. Geral: 473/787 docs relevantes (60 %; 42 % das págs.). Pendentes: ABNT 72, ISO 67, DIN 44,
  API 38, NR 17, DNV 14, BS 12, ASTM 10, ABS 8. A ficha vaso-pressao-asme-viii continua com a VIII-1 2001 (migrar p/ 2007 depois).
  BLOCO ABNT FECHADO (26/out, com 2 agentes a pedido): 0 pendentes ABNT (86 incorporadas, 7 cópias, 4 superadas). Config dos lotes em
  `ferramentas/docs_abnt.py` (FICHAS + EXCLUIDOS; gerar_docs importa docs_*.py; triagem lê os EXCLUIDOS) → 8 fichas NOVAS:
  abnt-desenho-tecnico (333), abnt-eletrica-instalacoes (278), abnt-eletrica-equipamentos (154), abnt-estruturas (301: 8800, 14762,
  6123, 7190-1/-5, 15708-5, 8261, ISO 6892), abnt-tubulacao-gas-medicao (187), abnt-icamento-cabos-amarras (197: 8400, ISO 2408/3108,
  11900-3, 13715-2, 16776), abnt-vasos-cilindros-hidraulica (26), abnt-seguranca-gestao-outros (202). Códigos/edições corrigidos pelo
  agente (17240:2010, não "17240-5"; 14039 "2005 comentada" = edição 2003; ISO/CIE 8995-1:2013…). OCR de 15 NBR por
  `ferramentas/ocr_lote.py ABNT 3 <k>` (grava `referencias/ocr/_origem.json` ocr→original; a triagem usa) — referencias/ocr 881 MB.
  recortes.py p/ ABNT: "Tabela/Figura/Quadro" (nº "B.1", "1.A)"); título "N — Título" aceito sem negrito; "Figura" procura ACIMA da
  legenda; tabela cresce por grade/moldura (traços e caixas encostados, não atravessa legenda "Figura"); prosa com acento; sumário
  (pág. com "Sumário"/≥3 linhas "título … pág." / ≥5 legendas sem desenho) e índice ("Figura 2;") ignorados; 1 página inteira por página.
  → 43 fichas, 8872 req., 558 normas, dados.js 14,2 MB, figuras 94 MB. Geral: 547/787 docs relevantes (69,5 %; 53 % das págs.).
  Pendentes: ISO 65, DIN 44, API 38, NR 17, DNV 14, BS 12, ASTM 10, ABS 8, ISA 6, AGMA 5, AWS 4, BV 4.
  BLOCOS ISO e DIN FECHADOS (26/out, 2 agentes: config + auditoria): 0 pendentes ISO (78 inc., 14 cópias, 1 superada) e DIN (44 inc.,
  4 superadas, 2 cópias). `ferramentas/docs_iso.py` → 8 fichas iso-* (fixadores 2, roscas, hidráulica, engrenagens, desenho-gps, materiais,
  offshore-containers-máquinas); `ferramentas/docs_din.py` → 6 fichas din-* (parafusos-porcas, arruelas-rebites-condições, anéis-chavetas-
  estrias, engrenagens, aços-molas, conexões-abraçadeiras). Excluídos com motivo: ISO 3730 (arquivo danificado), tradução não oficial da
  5167, DIN 125-2/17221/ISO 7049:1990 (superadas), cópias parciais. OCR: 20 ISO (+4042/10683 0,1 pt, 8434-4 fonte deslocada) e 31 DIN
  (`ocr_lote.py ORG 3 k [idioma] [--mapa]`; nomes repetidos ganham "-2"). referencias/ocr = 1,3 GB.
  recortes.py (auditoria ISO): "Figure N —" (ISO) procura acima; "Table 1 -" + título na linha seguinte; página escaneada (imagem ≥80 %
  ou tiras finas unidas) conta como OCR; distâncias × largura/612 (cópias OCR de 1 860 pt); tabela para em título de seção numerado em
  negrito. gerar_docs: normas curtas (ISO ≤ 25 págs., DIN ≤ 80) → páginas com desenho/grade sem item viram página inteira (sem capa,
  aviso, sumário, prefácio, bibliografia; escaneada: dígitos > 0,35 × letras, ou sem texto; DIN: toda escaneada e a 1ª página conta).
  Limitações conhecidas: figuras raster em cópias OCR saem como página inteira; 2ª linha de legenda às vezes cortada; figura que começa
  na página anterior; DIN 3960 (172 p. escaneadas) só 7 itens.
  → 57 fichas, 10 327 req., 660 normas, dados.js 15,7 MB, figuras 115 MB. Geral: 653/784 relevantes (83 %; 62 % das págs.).
  Pendentes (131): API 38, NR 17, DNV 14, BS 12, ASTM 10, ABS 8, ISA 6, AGMA 5, AWS 4, BV 4, MSS 4, AISC/AISI/ANSI/DNIT 1.
  BLOCO FINAL FECHADO (26/out, agentes): os 131 pendentes → `ferramentas/docs_offshore.py` (API, DNV, ABS, BV, IACS/IOGP) e
  `ferramentas/docs_outros.py` (NR, ASTM, ISA, AGMA, AWS, MSS, BS, AISC/AISI, energia/trilho/arruelas) → 25 fichas NOVAS
  (api-* 6, dnv-* 3, abs-* 3, bv-nr445, iacs-iogp, nr-* 2, astm, isa, agma, aws, mss, bs-* 2, estruturas-aco-aisc-aisi, outros-energia-trilho-arruelas).
  OCR de todos os sem texto: `ocr_lote.py TODOS 3 k -` (idioma por órgão); `referencias/ocr/_origem.json` (ocr → original) lido pela triagem.
  Excluídos: API 17D_e2 (danificado, OCR falhou), ISO 3730 (danificado), duplicatas.
  → 82 fichas, 14 562 req., 779 normas, dados.js 20,2 MB, figuras 169 MB, referencias/ocr 1,8 GB.
  TRIAGEM FINAL: incorporada 775, coberta por outra cópia 113, superada 82, fora de escopo 246 → 775/775 relevantes (100 %; 100 % das págs.).
  Fichas por documento (recortes de tabela/figura + itens) — os valores numéricos estruturados continuam só nas fichas temáticas.
  Auditoria do bloco final (agente) → recortes.py: negrito também pelo NOME da fonte (Bold/Black); `secao_l()` (nº "3.4.4" sozinho em
  negrito — BV; "2.4.7 Título" em fonte ≥ corpo+2 — DNV) encerra tabela/figura; DNV "Guidance note"/"---e-n-d---" encerram; sumário ABS
  (pontilhado na linha seguinte) e citação "TABLE 2." ignorados; figura: desenho = só elementos não-texto com envoltória ≥ 15×15
  (antes linha de texto bastava → página inteira); "Figure 30—…" sem espaço = legenda embaixo; figura acima não sobe além de item já
  recortado; página inteira descartada se os recortes cobrem > 45 % da página; PNG em cinza (16 níveis) só se > 15 % de cinza médio.
  Bloco final regerado: páginas inteiras 851 → 577 (resto = escaneados API 610/682, AWS A2.4, RP 520-I); figuras 167 MB.
  gerar_docs NÃO apaga imagens antigas: apagar assets/figuras/docs/<ficha>/ antes de regerar.
  27/out: as 58 fichas por documento regeradas com o recortes.py novo. Ajustes após comparar com o backup: página inteira só é
  descartada se a MESMA figura (nº-base, "26" ≡ "26-a)") já tem recorte; nº sozinho em negrito ("0.5" de cota) não conta como seção
  na busca acima da legenda; "TABLE 2." sozinho só é título se a linha de baixo é título (negrito/maiúsculas; em cópia OCR, inicial
  maiúscula); sumário ABS com título em 2–3 linhas e pontilhado no fim. Comparar sempre item a item com backup antes de aceitar.
  CATÁLOGO DO ACERVO T: FEITO (27/out, agente catalogador-acervo): `conteudo/catalogo.json` (1,9 MB) por `ferramentas/catalogar.py`
  — 8 369 arquivos → 3 933 documentos únicos (4 436 cópias; espelho "1 - NORMAS" em `copias`; MD5 entre nomes diferentes);
  ASME 1 267, ASTM 881, Petrobras 585, ABNT 215, SSPC 175, API 69…; superada 1 019 / vigente 344 / desconhecida 2 570;
  278 já em referencias/ (`em_referencias`); 214 sem título. Build: 4 822 documentos buscáveis; dados.js 21,9 MB. Cache em %TEMP%\uva_cat.
  REVISÕES (27/out, agente revisor-fichas) aplicadas: perfis-laminados (DIN 1025-1: I 100 t 6,8; I 180 r2 4,1; I 200 s 7,5; I 220 r2 4,9
  — regra r1 = s; tolerâncias I → EN 10024 DIN 1025-1 item 5 p3; NBR 7007 Tab. 1 p6); vaso-pressao-asme-viii (+UCS-57 RT total
  P-No.1 > 1 1/4 in; UCS-56(d)(3)(5) e nota 3; UG-16(c); UG-32(f)); nr-13 ("Exclusão" → "Dispensa (13.2.2)" — inspeção por PH continua);
  parafusos (ISO 4017 c máx. — rótulos TROCADOS na cópia p12–15; ISO 4033 M14; Ap. S 1,5P × UG-99 1,3; nota de torque → NORSOK L-005);
  tolerancias (NBR 6158 4.3.4 — resto do texto não extrai, abrir p8). Sem erro: NR-13 valores, 2768, 6158 Tab. 1/2 e 16 ajustes (400 linhas).
  UMA FICHA POR NORMA (27/out, pedido do usuário; agentes dev-site + extrator de info): 61 fichas-agrupamento movidas p/ conteudo/docs/;
  `separar_normas.py --gravar` → 779 `norma-<id>.json` (slug = "norma-" + id minúsculo, não-alfanumérico → "-"; código legível: 1º hífen
  vira espaço, NR/DNV ficam; título sem repetir o código). Itens/figuras agrupados em Tabelas / Figuras / Páginas (livros de código mantêm
  UG-, UW-…). Site: home com fichas temáticas + "Normas" por órgão/assunto (recolhido, filtro); página da norma com Escopo, Itens, Tabelas,
  Figuras, Em fichas temáticas (calculado em tempo de execução), Sumário (UVA_INDICE; cópia OCR via ocr_origem), Definições, Referências
  normativas (link p/ a norma se existir). Rotas #/ficha/norma-<slug> e #/norma/<ID>. dados.js compacto: 16,7 MB. → 800 fichas (21 temáticas + 779).
  Fluxo p/ mudar recortes: gerar_docs.py --gravar (→ conteudo/docs) → separar_normas.py --gravar → build.py.
  `info_normas.py` (~15 s; com ids = só imprime): escopo 702, definições 293 (3 111), referências normativas 574, "substitui" 129;
  `fonte: "ocr"` em 101 (texto pode ter ruído). Só do PDF (normas.json escopo é fallback no separar). Faltas: NRs sem "Objetivo"
  (NR-12/15/16…), livros (ABS MVR, BV Parte C), DIN antigas; escopo de subitem em ASME I, BV NR445-B, DNV 2.22; refs só nas 1as 30 págs.
  27/out (3 agentes): `ferramentas/docs_tematicas.py` → ficha-fonte `recortes-normas-tematicas` (77 normas que só tinham valores
  nas temáticas: NRs, B16.5, B31.3, AWS D1.1, ISO 898…; 2 500 recortes; fora II-D). Opção de doc `sem_paginas_inteiras` (gerar_docs)
  p/ documentos só de texto (NR-35, NR-13-PR: caixas/faixas cinza viravam "página inteira"). OCR NBR 13541-1/-2 (normas.json → ocr).
  Escopo à mão: `conteudo/escopo_manual.json` (10 NRs sem "Objetivo", item inicial) e `escopo_manual_agente.json` (37 normas;
  ASME I/BV NR445-B/DNV 2.22 substituem o de subitem) — lidos pelo separar_normas → escopo em 772/779. Categoria da ficha de norma
  = órgão-base (orgao() no separar; nome completo em "orgao"). Agentes fecharam: NR-13 Anexo II SPIE + 13.4.4.11 (106 req.);
  ISO 9013 Tab. 3 Δa, págs. 28/19, Fig. A.1 refeita; ISO 898-1 Tab. 6/7 (rosca fina), B18.2.6 Tab. 3/4/5 (porca pesada, F436,
  chanfrada), ISO 16047 fórmula 10.2/10.4. → 17 075 req., dados.js 18,6 MB, figuras 210 MB.
  27/out (tarde, agentes): fichas NOVAS guindaste-ponte-rolante (179 req.: NBR 8400, DNV 2.22, ABS Lifting, NR-11; API 2C e
  B30.2/4/5 não estão no acervo) e habitabilidade-plataforma (168 req.: NR-37, NR-24, NR-17, NR-15, ASTM F1166, NBR 8995-1, 10152).
  Auditoria dos recortes → recortes.py: traço de espessura 0 engrossado (Rect | Rect vazio ignorava traços → tabela sem a última
  coluna, figura vetorial "sem desenho"); tabela alarga pelos traços; legenda acima/abaixo por VOTO no documento (voto_legenda);
  fallback não pega desenho encostado em outra legenda; figura RASTER pega a imagem encostada na legenda; título para em seção e
  em linha de cabeçalho de tabela; nº "4.4-Bevel" → "4.4"; legenda repetida no cabeçalho da página descartada.
  gerar_docs: página com desenho não coberto por recorte → página inteira ("desenho sem título localizável").
  Imagens com medidas (pedido do usuário; 3 agentes): todo grupo com cota nas fichas temáticas tem desenho da norma ou esquema SVG
  ("Esquema ilustrativo (não é desenho da norma)", item "Esquema"). Textos das fichas sem citação de página (agentes; ~1 200 trechos).
  28/out: gerar_docs.desenho_pagina (página com desenho não coberto → página inteira) refinado: cobertura por ELEMENTO (≥ 60 % dentro de
  um recorte), faixas de cabeçalho/rodapé de 60 pt ignoradas, elementos repetidos em ≥ 3 págs. (vinhetas) ignorados, área ≥ 12 % da página.
  Poda das 2 540 "desenho sem título" → 1 868 removidas, 672 ficam. NR-15 Tab. 6/6A recuperadas (dedupe de legenda no cabeçalho exige
  outro texto na mesma linha). → 802 fichas, 18 120 req., 15 201 imagens de norma; figuras 230 MB, dados 106 MB;
  verificar_autossuficiente.py: 0 erros → referencias/ PODE ser removida.
  28/out (4 agentes): `ferramentas/completar_escaneadas.py <lista> --gravar` acrescenta PÁGINA INTEIRA nas fichas-fonte (conteudo/docs) a partir
  de listas de auditoria guardadas em `conteudo/completar/` — escaneadas.json (579 págs. de normas escaneadas com tabela/desenho sem
  imagem; gerar_docs pula escaneadas) e legendas.json (966 págs. com legenda de tabela/figura sem recorte: II-D 433 — gráficos de
  pressão externa, tabelas 2A/2B/5A…; FIG. das specs II-A/B/C; legendas sem negrito, "Table 4--Título", título longo). SE REGERAR
  uma ficha com gerar_docs, rodar de novo completar_escaneadas com as listas (é idempotente). cortados.json (394, "forcar": recorte
  de tabela TRUNCADO em cópia OCR — recortes.py encerra cedo); excluir.json (62 capas/avisos/formulários/slides); "girar" em
  escaneadas.json (121 páginas de lado). → 19 998 req., figuras 274 MB.
  28/out (tarde): listas a mais em conteudo/completar/ — truncadas_nativo (144), tabelas_sem_titulo (578), desenhos_perdidos (9),
  formulas (1 553, texto nativo; revisadas — score < 12 e SA/SB conferidos), formulas_escaneadas (242), outros_escaneadas (14),
  figuras_incompletas (51 + 32 escaneadas). excluir.json (213: capas, formulários, checklists, "Changes", propaganda) e
  `completar_escaneadas.py --limpar --gravar` tira das fichas-fonte as páginas excluídas. 2ª poda (sumário/SAMPLE ONLY/Guidance note DNV
  em desenho_pagina) → 522 "desenho sem título" restantes. extrair_textos.py REESCRITO (agente): rawdict, ligaduras, fontes de
  símbolo/matemáticas ASME 2007 ("p" → "="), linhas só de números mantidas (antes sumiam ~750 mil números de tabelas);
  `conteudo/completar/texto_fonte.json` {id: PDF} força a fonte do TEXTO (OCR refeito em referencias/ocr/v2/: AWS D1.1, API 682,
  B16.34, B1.5, API 5B…; tessdata_best psm 1 ou 400 dpi+binarização). → 22 318 req., 19 644 imagens, figuras 337 MB, textos 70 MB.
  Depois: tabelas_escaneadas_restantes (92), podas_recuperadas (136: páginas podadas com fórmula/tabela/figura real),
  nbr15280_1 (14; a marca d'água ABNT engana os detectores). COTAS: tabelas das fichas temáticas têm "figuras" (desenho com as letras
  das colunas; da norma em tem/ ou esquema SVG) — exibido na Consulta rápida (1º bloco; "ver acima" nos seguintes) e na aba Tabelas.
  Conferido tabela × desenho por agente (238 tabelas). → 22 560 req.
  continuacoes_tabela (279: tabela que continua na página seguinte sem título; 2 agentes). FIM DA AUDITORIA (28/out): 802 fichas,
  22 839 req., figuras 349 MB, dados 110 MB; verificador 0 erros → referencias/ PODE ser removida (as ferramentas que leem PDF param).
  >>> CONTINUAR AMANHÃ (29/out) — REPOSITÓRIO PÚBLICO (regra no topo das Regras). Estado em 28/out 17h:
  - Os 4 agentes PARARAM às 16h35 no limite da API (reset 19h). Feito até lá (conferido 16h45):
    (1) SITE: build.py já gera dados/dados_local.js (completo, 21,6 MB) + dados/dados.js (PÚBLICO, 5,0 MB: 23 temáticas +
        3 832 docs do catálogo) e AVISA as figuras de norma omitidas; index.html carrega o local se existir ("?publico=1" força
        o público) — testado: as duas versões abrem. app.js estava no meio da aba "Resumo"/busca de resumos (node --check OK);
        FALTA: terminar Resumo, destaque de cota (SVG inline embutido no dados.js), .gitignore, README.md, verificar --publico.
    (2–4) DESENHOS: 64 SVG em esquemas/; "cota" só em grating 4, habitabilidade 2, guincho 1, materiais 1 — quase tudo por fazer.
        Figuras de NORMA ainda nas temáticas (omitidas no público): 403 — tubulacao 85, flange 68, tolerancias-gerais 38,
        lingadas 32, guarda-corpo 23, parafusos 22, escada-marinheiro 21, icamento 19, perfis 14, tol.-fabricação 13, guindaste 11,
        passarela 11, solda 10, vaso 10, escada-degraus 8, ancoragem 5, nr-13 5, grating 4, habitabilidade 2, guincho 1, materiais 1.
    Retomar: mesmos 4 escopos (site; acessos; tubulação/fixação/estrutura; içamento/equipamentos) — prompts = regra do topo +
    "substituir cada figura de norma por SVG próprio desenhado do zero; 'cota' em todo requisito dimensional; sem valores no SVG".
    Conferir: `grep -c '"cota"' conteudo/fichas/<id>.json`; o build lista as figuras de norma restantes.
  - 29/out: SITE FEITO (agente): aba Resumo (1ª aba da norma), busca nos resumos, botão "cota" (SVG inline com a cota em laranja e
    " = valor"; painel fixo no desktop, linha abaixo no celular), .gitignore (+ dados/indice.js, normas_info.json,
    escopo_manual_agente.json = texto de norma), README.md, `verificar_autossuficiente.py --publico` (lê o .gitignore; sai 1 se houver
    pendência). build PARA se dados.js público citar imagem local. figuras_grupo.js lê dados_local.js. Pendências --publico:
    notas da II-D copiadas em inglês em materiais-asme-ii-d.json (tabelas 793–797) → reescrever. Resumos: piloto NRs em andamento.
  - 29/out 08h20 (todos os agentes parados no limite de 5 h até 12h50): figuras de norma nas temáticas 403 → 68 (só flange-asme-b16-5);
    163 SVG de cota; resumos 5 (NR-11, 12, 17, 18, 37 — faltam NR-13, 13-PR, 15, 24, 34, 35 do piloto). Em curso ao parar: agente
    tubulação/flange (falta flange), acessos (conferir fichas de acesso: o build já não lista figuras de norma nelas), site (mapa
    tabelas[].cotas {coluna: esquemas/x.svg#nome}, criado pelo agente de içamento — build já avisa colunas sem cota), notas II-D (reescrever).
    Retomar com SendMessage aos mesmos agentes ou novos com o mesmo escopo.
  - Notas da II-D REESCRITAS em português (materiais-asme-ii-d + propriedades-fisicas; 226 textos). extrair_iid*.py --gravar
    regravaria o inglês: aplicar depois o mapa `ferramentas/notas_iid_pt.py` (PT["1a:G5"] etc.).
  - 29/out 10h: 89 resumos. Usuário pediu MENOS RAM → 1 agente por vez. Parados (retomar em sequência, pulando o que já tem arquivo):
    lote 3 (ISO/ABNT/DNV/outros citados nas temáticas), especificações ASME-SA (formato curto), NBR restantes. Rodando: lote 2 (ASME/API/AWS/ASTM).
  - 30/out: REPOSITÓRIO PÚBLICO criado e enviado: https://github.com/matheusmerlim1/Referencias-normativas (branch main; 1º commit
    c2d79d0 = camada pública; autor git matheusmerlim1). Antes de cada commit: build + `verificar_autossuficiente.py --publico` = 0.
    Resumos: 714/779 (faltam ~65: ABS/BV/IACS/IOGP/ISA…, agente em curso). Depois: desenhos próprios com cotas nos resumos (só 78 têm cota).
  - 30/out: resumos 779/779 (commit 76007e2); GitHub Pages no ar (https://matheusmerlim1.github.io/Referencias-normativas/).
    COTAS NOS RESUMOS por lotes (1 agente): LOTE 1 FEITO (aae2ef7: acessos/ergonomia/NRs, 212 valores, +18 SVG). PAUSADO a pedido do
    usuário. Faltavam ~1 030 valores dimensionais sem cota em ~307 resumos. Próximos: lote 2 içamento (DNV-ST-E273/E271, DNV 2.22,
    ABS-LIFT, NBR 8400, NORSOK R-002, B30.x, ISO 3266, NBR lingadas); lote 3 tubulação/flange/solda (B31.3, B16.5/16.25/16.47/16.20,
    AWS D1.1, API RP 14E, VIII-1); depois o resto por uso. Sem valores no SVG; build + --publico = 0 antes de cada commit.
  - PRÓXIMO: (a) terminar o que os 4 agentes não terminaram; (b) RESUMOS próprios por norma (conteudo/resumos/<slug>.json, texto
    REESCRITO + valores/itens + esquemas) — 779 normas, por lotes de ~2–4 agentes, prioridade: as 91 citadas nas temáticas
    (NRs, B16.5, B31.3, AWS D1.1, ISO 898…), depois por órgão; ler o texto em dados/textos (local) e escrever com palavras próprias;
    (c) git init + 1º commit SÓ da camada pública (conferir `git status` contra o .gitignore e o --publico antes);
    gh CLI NÃO está logado — o usuário cria o repositório público (ou `gh auth login`) e passa o endereço; aí push.
  - referencias/ ainda existe (auditoria de imagens terminou; pode ser removida — o usuário decide; ver linha acima).
  Pendentes das revisões (antigos, agora FECHADOS): NR-13 Anexo II SPIE e 13.4.4.11; ISO 9013 páginas (p19/p28 segundo o revisor — não confirmado), Tab. 3 Δa,
  recorte Fig. A.1; ISO 898-1 Tab. 6/7 (rosca fina); ISO 16047 fórmula completa; B18.2.6 porcas/F436.
  Partes A/B/C 2007 (≈100 SA, 66 SB, 30 SFA): composição química e ensaios por spec — próximo; SA-516/240/285 NÃO estão na Parte A do acervo.
  Método barato: idx.js/índice p/ achar páginas → dump só das páginas → script em scratchpad com helpers (uva.py) → build → conferir.py.
  Depois: temas novos (B16.47, NORSOK L-005, B31.3, ISO 13920, parafusos/torque).
- Catálogo do acervo T: FEITO 27/out (`conteudo/catalogo.json`); falta a aba "Acervo" no site, se desejado.
- Agentes: em 13/out o usuário pediu para não usar; desde 26–27/out pede agentes (≈ 2 em paralelo, escopo estreito; coordenador aplica correções).
- Integrar as normas de `referencias/` (zips extraídos para `referencias/extraido/`, inventário em `conteudo/referencias.json`) — prioridade ISO 14122-1..4, NORSOK, NBR.
- Fichas novas: andaime, flanges (ASME B16.5), solda (AWS D1.1), parafusos/torque, tubulação (N-0057/N-0115), pintura (N-2…/SSPC), grating, olhais de içamento (DNV-ST-E273).
- Catálogo completo do acervo (`conteudo/catalogo.json`) e aba "Acervo" no site.
- Busca em texto completo (fallback) para temas sem ficha: índice por página dos PDFs principais.

## Diário 30/out – 15/dez/2026 (movido do CLAUDE.md em 15/dez/2026)

## ESTADO ATUAL (30/out/2026)
- 1 090 fichas = 23 TEMÁTICAS (curadas, públicas) + 1 067 de NORMA (`norma-*.json`, geradas, locais); 26 484 requisitos; 1 067 normas
  = 779 de referencias/ + AISC Shapes Database v15.0 (perfis W/HP/S/M/C/MC/L/WT/HSS em perfis-laminados — outra sessão, 8c1463a;
  sem texto completo → o verificador acusa 1 erro "norma sem texto completo") + 287 Petrobras N-xxxx do acervo T: (30/out).
- RESUMOS próprios (`conteudo/resumos/`): as 779 normas de referencias/ (todas com desenho e cota em todo valor geométrico;
  sem geometria → conteudo/cotas_dispensadas.json) + Petrobras em andamento (lote P1 pintura). Contagem: `cotas_pendentes.py`.
- 327 SVG próprios em `assets/figuras/esquemas/`; as 23 temáticas NÃO têm mais figura de norma (tudo trocado por SVG).
- Catálogo do acervo T: 3 933 documentos únicos (`conteudo/catalogo.json`) → buscáveis no site como "Documentos no acervo".
- Triagem de `referencias/`: 775/775 documentos relevantes incorporados (100 %). Auditoria de imagens encerrada (28/out).
- `verificar_autossuficiente.py` = 0 erros → `referencias/` (6,7 GB) PODE ser removida — o usuário decide. Sem ela param as
  ferramentas que leem PDF (gerar_docs, recortes, info_normas, extrair_textos, crop, dump, ocr).
- Tamanhos: dados/dados.js público 9,3 MB; dados_local.js 25 MB; assets/figuras 351 MB (quase tudo local); dados/ 122 MB.
- Commits: c2d79d0 camada pública · 76007e2 resumos · aae2ef7…e13b09c cotas lotes 1–6 · 770dafb lote 7 (desenho em todo resumo)
  · 27c86dc lote 8 (desenhos específicos). Preferência do usuário (30/out): "quanto mais desenhos detalhados melhor" — sempre
  preferir desenho específico da peça/ensaio da norma ao genérico da família.

## O QUE JÁ FOI FEITO (resumo; detalhes em HISTORICO.md)
- **Site** (app.js/style.css/index.html): busca com sinônimos PT/EN e por prefixo no texto completo; home com temáticas + "Normas"
  por órgão/assunto; ficha em abas (Consulta rápida | Requisitos | Tabelas | Figuras | Notas); página da norma com Resumo (1ª aba),
  Escopo, Itens, Tabelas, Figuras, Em fichas temáticas, Sumário, Definições, Referências normativas; consulta-tabela com filtros em
  cascata; botão "cota" (SVG inline com a cota em laranja e " = valor"); calculadoras escada / escada-marinheiro / consulta-tabela.
- **Fichas temáticas (23)**: escada-degraus, escada-marinheiro, escada-portatil, guarda-corpo, passarela-plataforma-rampa,
  grating-piso-grade, ancoragem-linha-de-vida, habitabilidade-plataforma, icamento-unidade-portatil, lingadas-acessorios, guincho,
  guindaste-ponte-rolante, tolerancias-fabricacao-estrutural, tolerancias-gerais-ajustes, solda-estrutural, tubulacao-processo,
  flange-asme-b16-5 (B16.5/B16.47/NORSOK L-005/juntas), parafusos-porcas-arruelas, perfis-laminados, vaso-pressao-asme-viii,
  nr-13-caldeiras-vasos, materiais-asme-ii-d, propriedades-fisicas-asme-ii-d. Todas revisadas contra o PDF.
- **Fichas por norma (779)**: recortes de tabelas/figuras, páginas inteiras de escaneadas/desenhos, itens, escopo, definições —
  geradas de `conteudo/docs/` (fichas-fonte por bloco: ASME, ABNT, ISO, DIN, offshore, outros, recortes-normas-tematicas).
- **OCR**: Tesseract 5.4 (eng+por); `referencias/ocr/` (1,8 GB) + `ocr/v2/` (refeitos); `_origem.json` mapeia OCR → original.
- **Camada pública**: .gitignore, README.md, build com 2 saídas (para se dados.js público citar imagem local), --publico no
  verificador, notas copiadas em inglês reescritas (II-D, B16.5), resumos reescritos, GitHub Pages no ar.
- **Cotas nos resumos — LOTE 1 FEITO** (aae2ef7): acessos/ergonomia/NRs — ASTM F1166, ABS-ERGO, NR-12/13/18/24/34/35/37,
  2 specs de cliente (hoje só na camada local), NBR 14718, NBR 15708-2, ISO 14122-2/-3 → 212 valores, +18 SVG.
- **Cotas nos resumos — LOTE 2 FEITO** (30/out, içamento): DNV-OS-H205, ABS-LIFT, NBR 11900-2/-3, 13715-2, ISO 2408, E271,
  Z359.14, NORSOK R-002, B30.7/10/26, ISO 3266, NBR 13543/6327/15516-1/-2/16325-2, guia padeye → 52 valores, +6 SVG, 3 SVG ampliados.
  Encaixes aproximados (rever se quiser): banda/inclinação → guindaste-ponte-rolante-banda-trim#banda; ISO 3266 ±5° →
  interface-olhal-manilha#desvio-plano. Sobraram p/ outros lotes: API 9A (ensaios), NBR 16776 (plataforma elevatória).
- **Cotas nos resumos — LOTE 3 FEITO** (30/out, tubulação/flange/solda/vaso/estrutura): B31.3 (8), AWS D1.1 (11), B16.5/25/47/20/21,
  API 14E, VIII-1 UG/UW, B18.2.6, ISO 13920, DNV-OS-C101, EN 10034, API 1104 → 59 valores, +5 SVG, 8 SVG ampliados. Sem pendência
  dimensional: B16.9/11/34/48, B31.4/8, B36.10M, IX, VIII-2, ISO 4032. Agora: 1013 valores com cota; ~974 dimensionais sem cota em 312
  resumos (muitos são faixa de aplicação/condição — o regex não distingue).
- **Cotas nos resumos — LOTE 4 FEITO** (30/out; coordenador + 1 agente): NRs 10/11/15/16/17/19/21 (93 valores, +7 SVG resumo-nr-*,
  NR-10 ganhou cota-rr-rc) e 36 NBR/IEC (211 valores, +26 SVG: desenho técnico, SPDA, gás, esgoto, vento, IP, PEMT, tubos com
  costura, placa de orifício, ensaio de tração…). Agora: 1317 valores com cota; ~688 com unidade sem cota em 294 resumos; 274 SVG.
  Scripts reaproveitáveis (scratchpad da sessão, podem sumir): aplicar.py preserva o formato do JSON (indent 1, valores compactos).
- **Cotas nos resumos — LOTE 5 FEITO** (30/out; coordenador + 1 agente): ISO/DIN (50 valores; +4 SVG: fixadores-pontas-rosca,
  fixadores-rebite-anel-o-rosca-conica, hidraulica-cilindro-instalacao, engrenagem-perfil-referencia) e specs ASME II SA/SB
  (54 valores; +7 SVG asme-ii-*: ensaios de tubo, dobramento, Charpy, UT de chapa, arame, fundido, tubo em U). A maioria dos
  "pendentes" das specs era °F/%/ksi/escopo. Removidos 17 SVG da 1ª geração sem cota e sem uso. Ferramenta nova cotas_pendentes.py.
  Agora: 1 421 valores com cota; 232 dimensionais sem cota em 155 resumos (pela ferramenta, que já ignora °C, m/s, m², m³); 268 SVG.
- **Cotas nos resumos — LOTE 6 FEITO = FECHAMENTO** (30/out; coordenador + 1 agente). Regra nova do usuário: "tente sempre botar
  algum desenho para simplificar a norma" → FAIXAS/LIMIARES de grandeza geométrica também ganham cota (Ø 4–42 mm → cota no Ø);
  só fica sem desenho o que não tem geometria (registrado com motivo em conteudo/cotas_dispensadas.json, 83 valores).
  cotas_pendentes.py = 0 pendentes; 1 570 valores com cota. Todo resumo de asme/api/dnv/abs/bv/astm/isa… ganhou ≥ 1 esquema
  (genéricos por família: asme-ii-chapa-espessura, tubulacao-processo-tubo-diametros-parede, asme-ii-arame-diametro, end-metodos,
  valvula-dimensoes, poco-bop-arvore, bomba-centrifuga-selo, ensaios-laboratorio…). 284 SVG.
- **LOTE 7 FEITO** (30/out): os 128 resumos sem desenho (ISO, DIN, NBR, NR, BS, AGMA, MSS…) ganharam esquema de conceito →
  779/779 resumos com desenho (`cotas_pendentes.py --sem-desenho` vazio; `--svg` vazio). +18 SVG: area-classificada-zonas,
  aterramento-queda-potencial, combustao-queimador-seguranca, documento-citacao-referencia, espaco-confinado, gestao-ciclo-melhoria
  (ISO 9001/NR-01/NR-09/ISO TR 14121-2), instrumento-pressao-digital, obras-maritimas-defensas, painel-baixa-tensao, residuos-fluxo,
  chavetas-aneis-travas, engrenagem-par-folga (ISO 6336, DIN 3960…), rugosidade-perfil-simbolo, transmissao-correia-corrente,
  conteiner-iso, e do agente: parafusos-cabecas-tipos, fixadores-camadas-superficiais, abracadeira-mangueira. 302 SVG.

## PRÓXIMOS PASSOS (continuar daqui)
Lotes 1–7 feitos (30/out): todo valor geométrico tem cota e todo resumo tem desenho. Próximo (opcional): revisar os
   encaixes aproximados (desenhos genéricos por família) e trocar por desenhos específicos nas normas mais consultadas. Commit + push ao fim de cada lote (pedido do usuário).
   LOTE 8 (30/out, "quanto mais desenhos detalhados melhor"): genéricos trocados por ESPECÍFICOS — válvulas (alívio PSV → RP 520;
   gaveta/esfera → API 600/608/6D, B16.10; ensaio de fogo → 607/6FA; controle + ensaio 2D/6D → ISA 75.x), RP 14C (vaso com
   PSH/PSL/LSH/LSL/SDV), offshore (unidade-offshore-tipos → BV NR445 A/B/D, OS-C201; cargas-acidentais → RP-C204; estabilidade-lastro
   → RP-H104/NR445-B; protecao-catodica → RP-B401; processo-offshore-layout → RP 14J, OS-E201, ABS gasdisp), END por método
   (end-radiografia, end-ultrassom, end-superficie-pt-mt-acfm, end-emissao-acustica → Seção V SE/SD), poco-coluna-revestimento
   (5CT, 5D, 7-1, 7K, 10D), ensaio-aderencia-corrosao (D4541, G48, SB-858, ISO 15156), ensaio-plasticos (D1238, D955, D618).
   build.py agora RECUSA SVG com XML inválido ('<'/'&' solto em rótulo). 319 SVG.
   LOTE 9 (10/nov, feito em outra máquina SEM a camada local — só resumos públicos + SVG): asme-ii-chapa-espessura (118) trocado
   e APAGADO → asme-ii-chapa-vaso (35; cotas t, t-max, t-normalizacao, largura, comprimento), asme-ii-chapa-folha-tira (36;
   t, largura, abaulamento, planicidade), asme-ii-chapa-cladeada (3), asme-ii-forjado (28; secao, t), asme-ii-estrutural-produtos
   (SA-6/572/283, AISI S100 #t-frio, AWS D1.1), asme-ii-tracao-espessura-z (SA-770), vaso-conformacao-frio (UCS-79); UT de chapa →
   asme-ii-chapa-ultrassom (+cota-t), SA-388/745 → end-ultrassom, SA-275 → end-superficie-pt-mt-acfm.
   LOTE 10 (07/dez): tubulacao-processo-tubo-diametros-parede (140 resumos, 227 cotas) → 8 específicos: tubo-pipe-nps-schedule (64),
   tubo-caldeira-trocador (37), tubo-nao-ferroso (15), tubo-grande-diametro-soldado (8), tubo-mecanico, tubo-cerca-poste,
   tubo-pequeno-diametro-sanitario, tubo-centrifugado (cotas t-min, t-media, ovalizacao, retilineidade, bisel, sobremetal…).
   O genérico fica só na temática tubulacao-processo. Bloco B do acervo (ABS MVR, CNEN, MSS, ISA, OHSAS, AWS, IMCA…) e bloco C
   (specs de cliente, só local) estão com OUTRA sessão (projeto-uva-ef, 07/dez) — não mexer em docs_acervo_b.py/conteudo/docs/acervo-b-*.
   LOTE 11 (07/dez): asme-ii-arame-diametro (97 resumos, 144 cotas) trocado e APAGADO → barra-produtos-asme-ii (34),
   arame-vareta-solda-nua (15), arame-revestido-metalico (13), arame-trefilado-fio-maquina (13), eletrodo-revestido-smaw (8),
   arame-tubular-fcaw, tig-eletrodo-tungstenio-inserto, brasagem-junta-metal-adicao; molas/protensão → arame-mola-ensaios.
   LOTE 12 (07/dez): ensaio-tracao-corpo-prova (95 resumos, 115 cotas) trocado e APAGADO → tracao-cp-redondo-usinado (39),
   tracao-cp-retangular-chapa (22), tracao-alongamento-ruptura (13), tracao-barra-arame-inteira (12), tracao-cp-tubo (7),
   fundido-barra-ici-tracao, fixador-cp-usinado-tracao, maquina-ensaio-tracao, tracao-cp-plastico-halter.
   LOTE 13 (07/dez): asme-ii-fundido + asme-ii-forjado (98 resumos, 104 cotas) trocados e APAGADOS → fundido-corpo-pressao-parede (18),
   forjado-secao-tratamento-termico (17), fundido-reparo-solda-cavidade (14), fundido-forjado-tolerancia-marcacao (11),
   forjado-vaso-temperado-cp (10), fundido-molde-areia-coquilha (9), barra-forjada-tarugo-amostras, fundido-microfusao-cacho
   (+ reaproveitados flange-forjado-ensaios, fundido-bloco-y-quilha, tubo-centrifugado…).
   LOTE 14 (08/dez): pintura — sspc-ps-sistema-demaos APAGADO; pintura-condicoes-aplicacao sai dos públicos (fica só em resumos_local);
   326 cotas em 120 resumos → jato-perfil-ancoragem-medicao (23), pintura-sistema-3-4-demaos (32), pintura-sistema-vinilico-wash-primer (11),
   pintura-sistema-pelicula-espessa (8), pintura-primer-zinco-uma-demao (13), pintura-ponto-orvalho-medicao (50), tinta-faixa-aplicacao-por-tipo (40).
   sspc-jato-graus-limpeza fica (já é o específico dos graus SSPC/NACE).
   LOTE 15 (08/dez): tubo-costura-dimensoes e asme-ii-dobramento-cp APAGADOS; asme-ii-tubo-ensaios só em resumos_local. 349 cotas em
   96 resumos → tubo-ensaio-achatamento (19), tubo-ensaio-alargamento-flangeamento (11), tubo-ensaio-dobramento-reverso (6),
   tubo-curvamento-mandril (5), dobramento-guiado-solda (12), dobramento-chapa-tira-raio (16), dobramento-barra-arame-pino (13),
   tubo-retangular-estrutural-tolerancias (11), tubo-costura-cordao-rebarba (7), tubo-ponta-inspecao (14) + famílias de tubo dos lotes 10.
   LOTE 16 (08/dez): arame-mola-ensaios, sspc-tinta-ensaios-liquida/-pelicula ficam só como figura de seções gerais (sem valor);
   421 cotas em 84 resumos → arame-mola-enrolamento-mandril (22), arame-mola-secao-superficie (17), descarbonetacao-corte-metalografico (16),
   arame-protensao-relaxacao-torcao (5), tinta-finura-moagem-hegman (23), tinta-escorrimento-aplicador-entalhes (20), tinta-flexibilidade-mandril (15),
   tinta-nevoa-salina-risco (14), tinta-imersao-tubo-painel (6), tinta-impacto-abrasao-dureza (9) + tracao-barra-arame-inteira#D, tinta-painel-ensaio.
   LOTE 17 (09/dez): revestimento-massa-corpo-prova APAGADO; pintura-esquema-camadas, pintura-preparo-superficie e galvanizacao-imersao-ensaios
   só em resumos_local. 350 cotas em 72 resumos → pintura-esquema-por-condicao (21), chapa-revestida-amostragem-dobramento (15),
   revestimento-massa-remocao-quimica (6), galvanizacao-fogo-peca-camada (8), arame-zincado-aderencia-mandril (7), pintura-inspecao-frequencia-pontos (3),
   pintura-galvanizado-nao-ferroso (2), pintura-preparo-manual-mecanico-retoque (11), galvanizacao-aderencia-martelo-incisao (2), galvanizacao-ensaio-preece (3).
   LOTE 18 (09/dez): barra-laminada-secoes-tolerancias, ferro-fundido-barra-ensaio, tubo-aco-corrugado, ferroliga-granulometria e
   chapa-tira-tolerancias APAGADOS; 360 cotas em 85 resumos → barra-secao-forma-tolerancias (21), barra-retilineidade-comprimento (8),
   barra-amostragem-meio-raio-tarugo (9), ferro-fundido-barra-separada-molde (11), ferro-fundido-ensaio-transversal-impacto (8),
   tubo-corrugado-onda-costuras-juntas (7), tubo-aco-nervurado-espiral (3), tubo-corrugado-revestimento-pavimento-forro (9),
   ferroliga-peneiras-pedaco (14), chapa-tira-espessura-coroa-bordas (12) + chapa-fina-defeitos-forma, chapa-ondulada-estrutural-a761,
   tubo-ferro-fundido-ponta-bolsa (+cota-revestimento-externo).
   LOTE 19 (09/dez): sspc-tinta-pelicula-umida-seca APAGADO; tinta-painel-ensaio só em resumos_local; tinta-espessura-pelicula-seca fica
   (NBR 10443, Tooke). 269 cotas em 83 resumos → tinta-rendimento-teorico-camada (29), tinta-demao-umida-seca-pente (41),
   tinta-demao-espessa-limites-defeitos (12), tinta-secagem-estagios-pelicula, tinta-celula-potencial-falha, tinta-paineis-substratos (30),
   tinta-pelicula-ensaio-aplicacao-cura (26), tinta-cobertura-brilho-cor, tinta-pelicula-seca-produto-camadas (8).
   LOTE 20 (09/dez): cordoalha-zincada-ensaios, tela-cerca-tipos e fixadores-camadas-superficiais APAGADOS; 276 cotas em 46 resumos →
   cordoalha-construcao-passo-fios (14), cordoalha-emendas-carretel (9), cordoalha-ensaio-tracao-alongamento (11), tela-alambrado-losango-ourela (6),
   tela-campestre-fios-graduados, tela-hexagonal-dupla-torcao, gabiao-colchao-hexagonal-caixa, arame-revestido-pvc-ensaios (4),
   fixador-rosca-revestida-folga (11), fixador-revestimento-sistemas-camadas (12) + arame-zincado-aderencia-mandril, arame-revestido-metalico.
   LOTE 21 (09/dez): tubo-costura-extremidade-ensaios, chapa-fita-dimensoes e asme-ii-charpy-expansao-lateral APAGADOS; valvula-dimensoes
   só em resumos_local/fichas. 71 cotas em 47 resumos → tubo-ponta-chanfro-solda-topo (9), charpy-cp-posicao-reduzido-expansao (11),
   valvula-bordo-globo-bronze, valvula-bordo-redutora-efv, valvula-controle-globo-face-a-face, galvanizacao-ferragens-classes,
   fita-aco-armacao-cabo-arame-chato, isolamento-chapas-telhas-revestimento (+ cotas novas em spda-captacao-descidas, pintura-galvanizado-nao-ferroso).
   Com isso a troca de genéricos por família está ESGOTADA: os SVG mais citados que restam são os das fichas temáticas (parafusos-*, escada-*,
   guarda-corpo-*), já específicos. Próximo (opcional): desenhos dedicados para normas cujo resumo só usa SVG de outra norma.
   LOTE 22 (14/dez) = início da fase "desenho dedicado por norma" (resumo com ≥ 12 cotas e ≥ 60 % delas num SVG de família usado
   por ≥ 8 resumos): 11 SVG, 254 cotas reapontadas — tanque-petrobras-n0270-teto-fixo-fundo-costado/-teto-flutuante,
   tanque-baixa-pressao-petrobras-n2936-caldeiraria, vaso-pressao-petrobras-n0253-projeto, vaso-petrobras-n0268-fabricacao-oficina,
   vaso-petrobras-n0269-montagem-campo, valvula-retencao-wafer-dupla-portinhola-api594, aco-naval-a131-chapa-perfil-ensaios,
   folha-flandres-a623-caixa-base-medicoes, cerca-alambrado-acessorios-f626, aco-ferramenta-a681-barras-forjados-chapas.
   Tabela de tolerâncias da N-0268/0269 fica em vaso-tolerancias-fabricacao (já é o desenho dela). Próximos candidatos (mesmo
   critério): F606, B36.19M, SSPC PA-1, N-2913, A668, A641, A109, SA-278, SSPC PS-19/20, N-0002, A764, SSPC SP-COM, N-2677/2628, A807, A48.
   LOTE 23 (14/dez): 14 SVG dedicados, 251 cotas em 14 resumos — F606, B36.19M, SSPC PA-1 (só temperatura/orvalho; o resto já era
   sspc-pintura-aplicacao-pa1), N-2913, N-0002, A668, A641, A764, A109, SA-278, A48, SSPC PS-19, PS-20, A807. Próximo: rodar de novo
   o ranking (resumo com ≥ 12 cotas e ≥ 60 % num SVG usado por ≥ 8 resumos) e seguir com os seguintes.
   LOTE 24 (14/dez): 21 SVG dedicados, 270 cotas em 21 resumos — SSPC SP-COM/PS-21/PS-4, Petrobras N-2677/2628/2288/2630/1735/0442/0271,
   ISO 7090, ASTM F1712/F1098 (letras A/S/X conferidas na Fig. 1)/A795/A416/A363/A778/A682/A653/A269, NBR 8261.
   LOTE 25 (14/dez): 23 SVG dedicados, 244 cotas em 23 resumos — SSPC GPP-17.1, PS-15 e 21 ASTM (A82, A111, A321, A327, A368, A407,
   A434, A438, A591, A635, A707, A817, A818, A823, A849, A853, A917, A928, A929, A953, A954). Pulados (o SVG já é o deles): ASME VIII-1 UG,
   SSPC GPP-5.1. FASE "desenho dedicado" PRATICAMENTE ESGOTADA: o que resta no ranking tem ≤ 10 cotas e desenho de família já próximo
   da peça — retomar só se o usuário pedir.
   LOTE 26 (14/dez, usuário pediu para continuar): 46 SVG dedicados, 360 cotas em 46 resumos (normas com ≥ 7 cotas): Petrobras N-1550/0076,
   NBR 6323/15280-1, ASTM E23, API 602/526, ASTM A123/A709/A514/A536/A356/A633/A710 e mais 24 ASTM, SSPC SP-11/GPP-2.0/17.3/17.5/17.6,
   ASME A112.19.2M/19.3/19.4M. Figuras conferidas no PDF: A536, A897 (corrigido texto: C = altura da perna), A754, A436.
   LOTE 27 (14/dez): 43 SVG dedicados, ~243 cotas em 43 resumos (normas com ≥ 5 cotas): Petrobras N-2104, SA-450, 25 ASTM (A588, A242,
   A197, F871, A99, A922, A844…), SSPC PA-4, GPP-12.0 e 15 sistemas PS (1.04/1.07/1.09/1.11/1.12, 2.00/2.03/2.05, 3.00, 8.00, 10.01/10.02,
   15.01/15.02 — camadas próprias de cada um). Pulados: ISO 4014, ISO 4753 (SVG já dedicado). Restam só normas com < 5 cotas → FASE ENCERRADA.
1. **Cotas nos resumos** — faltam ~1 049 valores dimensionais sem cota em 316 resumos. Um agente por vez, por lote. O agente:
   reutiliza SVG existentes (acrescenta grupo `cota-<nome>` sem quebrar os que já existem), só cria SVG novo DO ZERO (só rótulos,
   nunca números; rodapé "Esquema ilustrativo (não é desenho da norma) — sem escala."), põe `"cota"` no valor e o SVG em `figuras`
   da seção; pula o que não é medida geométrica (carga, tempo, pressão, lux, faixa de aplicação, tamanho de objeto); não altera
   textos/valores. Coordenador: build + `--publico` = 0 → olhar os SVG novos (Edge headless --screenshot) → commit + push.
   - ~~Lote 2 — içamento~~ (FEITO): DNV-ST-E273 (3), DNV-ST-E271 (6), DNV-2.22 (5), ABS-LIFT-2021 (6), NBR-8400 (4), NORSOK-R-002 (5),
     ASME-B30.26 (5), B30.10 (2), B30.7, ISO-3266 (3), NBR-15637-1, 15516-1/-2, 13543, 6327, 11900-4, 16325-2, 14628,
     ANSI-Z359.14 (4), DNV-OS-H205 (7).
   - ~~Lote 3 — tubulação/flange/solda/vaso~~ (FEITO): ASME-B31.3 (18), AWS-D1.1 (22), B16.5 (8), B16.25 (6), B16.47 (6), B16.20 (4),
     API-RP-14E (8), NORSOK-L-005, ASME-VIII-1-UG (4)/UW (6)/UCS (7), B18.2.6 (5), ISO-898-1, ISO-9013, ISO-13920, API-RP-2A,
     DNV-OS-C101 (4).
   - ~~Lote 4~~ (FEITO: NRs + NBR). **Lote 5+**: resto por uso — NR-15 (23), NR-17 (17), NR-11 (12) e as demais.
   - Sobras do lote 1 (4 em F1166, 4 em NR-37, 9 em NR-12…): o agente julgou não-geométricas; não refazer.
   - Contagem de pendentes: `python -P ferramentas/cotas_pendentes.py` (ordem = uso nas temáticas; ignora °C, m/s, m², m³);
     `… cotas_pendentes.py norma-nr-15` lista os valores com índice seção.valor; `--svg` lista esquemas que ninguém cita.
2. **Figuras nos resumos** (baixa prioridade): só ~28 resumos têm `figuras`; normas sem valor dimensional podem ganhar esquema de conceito.
3. **Decisão do usuário**: remover `referencias/` (pode; ver Estado).
   **Acervo T: ainda NÃO analisado** (30/out): do catálogo (3 933 docs), 3 655 não estão em referencias/ → 2 648 não superados
   (ASTM 881, Petrobras N-xxxx 517, ABNT 203, SSPC 175, ASME 133, specs SBM/MODEC/Equinor/Gran ~220, livros 58, MTE 37).
   Só têm catálogo (título/código); incorporar = ler do T: (somente leitura) → fichas/resumos próprios, por lotes e prioridade.
   **BLOCO PETROBRAS (iniciado 30/out):** 287 normas N-xxxx (edição mais nova; volumes 2025 quando há; todas com texto) →
   ferramentas/docs_petrobras.py (7 fichas-fonte por assunto: pintura-isolamento 35, tubulacao-valvulas 30, solda-inspecao 43,
   equipamentos 35, eletrica-instrumentacao 23, estruturas-civil-seguranca 22, desenho-geral 99) → gerar_docs --gravar (3 643
   recortes, local) → separar_normas → info_normas → extrair_textos <ids> → indexar_textos → build. Commit 0ccaf88 (normas.json).
   gerar_docs: Petrobras fora da regra "norma curta" (quadro de cabeçalho em toda página virava página inteira).
   Limitação: 5 normas (N-1758, 1728, 2200, 0108, 1742) têm fonte subset deslocada nas FIGURAS ("9iOYXODV" = "Válvulas":
   código = glifo; ASCII +29; acentos na ordem Mac: i→á, m→ã, o→ç…) — legendas/texto dessas figuras saem embaralhados.
   FALTA: RESUMOS PRÓPRIOS (público) por lote de assunto, 1 agente por vez; ler texto com
   `python -P ferramentas/texto_norma.py PETROBRAS-N-0013 [pág-ini pág-fim]` (--paginas = tamanho).
   LOTE P1 PINTURA FEITO (17/nov): 35/35 resumos (+23 hoje; +15 SVG: isolamento-protecao-pessoal/-calculo-espessura/
   -acessorios-fixacao, embarcacao-pintura-casco-tanques, embarcacao-cores-identificacao, plataforma-zonas-revestimento,
   vaso-revestimento-metalico, refratario-revestimento, fibra-ceramica-revestimento, refratario-inspecao, duto-revestimento-junta-campo,
   duto-concreto-lastro, duto-corrosao-interna-monitoracao, tubo-revestimento-interno, tanque-esfera-revestimento-interno).
   "conferir": N-1661/1841 (viscosidade SCF4; prazos de imersão), N-2432 (impacto 6 000 J Tab. 6 × ≥ 3 000 J 7.2.39.2), N-2911
   (texto só vetor → lido por OCR: Tab. 14 e aderência 12 × 15 MPa), N-2913 (pull-off por condição). N-2037 usa a 1ª emenda (12 MPa).
   LOTE P2 TUBULAÇÃO FEITO (17/nov): 30/30 resumos (344 valores, 226 com cota) + 26 SVG (tubulacao-montagem-soldas,
   ligacao-flangeada-alinhamento, tubulacao-teste-pressao, tubulacao-suportes-vaos, tubulacao-ponte-tubovia, tubulacao-arranjo-bomba,
   purgador-vapor-estacao, tubulacao-dreno-suspiro, aquecimento-vapor-tracing, trocador-casco-tubos, valvula-embalagem-preservacao,
   tubulacao-simbolos, filtro-temporario-gaveta, peca-insercao-flanges, forno-tubular, junta-dilatacao-bacia, tubulacao-identificacao,
   tubulacao-isometrico-planta, caldeira-aquotubular-montagem, caldeira-flamotubular, trepanacao-hot-tap, instrumentacao-linha-impulso,
   tubulacao-inspecao-espessura, end-tubo-inspecao-automatizada, radiografia-espessura-tubulacao, ponte-tubulacao-cargas).
   "conferir": N-0042 (fórmula ΔP do ramal reconstituída), N-0057 (espaçamento entre tubos só nas Figs. A.8.1/A.8.2), N-1758
   (faixas do tipo P-1 vêm de legenda embaralhada), N-1823 (aquecimento > 4 pol × > 6 pol; furação 1,5 mm e calço 5 mm truncados),
   N-2163 (teste de fluxo com giz), N-2396 (fórmula da rotação da bobina). N-0118: cota W genérica (norma não define W no texto).
   LOTE P3 SOLDA E INSPEÇÃO FEITO (17/nov): 43/43 resumos (42 pelo agente, que parou no limite da API; N-2368 PSV pelo
   coordenador) + 34 SVG: acessorios-carga-descarte, automacao-eletrica-arquitetura, desaerador-inspecao, duto-faixa-interferencias, duto-submarino-inspecao, end-estanqueidade-bolha, end-identificacao-ligas-ima-pontos, end-liquido-penetrante-etapas, end-metalografia-replica, end-particulas-magneticas-yoke, end-radiografia-arranjo-filmes, end-termografia-camera-alvo, end-ultrassom-cabecote-angular, end-ultrassom-fundido-forjado, end-ultrassom-phased-array-tofd, end-visual-direto-remoto, flare-inspecao-drone, forno-serpentina-inspecao, guindaste-raio-cabo-guia, mangote-maritimo-inspecao, poco-teste-formacao, recalque-pinos-tanque, resfriador-ar-feixe, solda-consumiveis-estufa, solda-consumivel-chapa-teste, solda-descontinuidades-tipos, solda-desempenho-soldador, solda-preaquecimento-medicao, solda-raiz-purga-reparo, solda-seguranca-trabalho-quente, solda-subaquatica-camara-molhada, tanque-atmosferico-inspecao, turco-baleeira-teste-descida, vaso-teste-pressao-servico.
   LOTE P4 EQUIPAMENTOS FEITO (17/nov): 35/35 resumos (579 valores, 371 com cota; 32 pelo agente, que parou no limite da API;
   N-2670, N-2673, N-2728 pelo coordenador) + 18 SVG: bacia-contencao-dique, bomba-centrifuga-conjunto, bomba-dosadora-rotativa,
   compressor-alternativo, compressor-centrifugo, misturador-tanque, olhal-icamento-anel-reforco, tanque-atmosferico-projeto,
   tanque-base-tratamento, tanque-selo-pw, turbina-gas, turbina-vapor, vaso-acessorios-externos, vaso-acessorios-internos,
   vaso-pressao-projeto-petrobras, vaso-tolerancias-fabricacao, navio-tanque-carga-medicao-limpeza, caldeira-recuperadora-hrsg.
   "conferir": N-0253 (Fig. A.3 classe × diâmetro), N-0270 (fórmula), N-0906 (30 % acima da vazão nominal, redação ambígua),
   N-1742 (Fig. A.2 fonte embaralhada), N-2054 (tabela de selas, colunas A–J não reproduzidas), N-2648 (texto em colunas fragmentado).
   LOTE P5 ELÉTRICA/INSTRUMENTAÇÃO EM ANDAMENTO (17/nov): 11/23 pelo coordenador — N-0898, 1493, 1659, 1711, 1973, 1996, 1997, 2201,
   2791, 2802, 2833 (+8 SVG: bandejamento-cabos, diagrama-eletrico-simbolos, protecao-catodica-drenagem, caixa-enfiacao-manhole,
   documento-carimbo-retangulo-reservado, rede-eletrica-subterranea, instrumento-instalacao-processo, transformador-seco-iluminacao).
   19/nov: 4 agentes em paralelo (pedido do usuário) → P5 COMPLETO 23/23; P6 19/22; P7 49/99 (+69 SVG, commit ea217bf).
   Todos pararam no limite da API. Paralelo sem conflito: só 1 agente mexe em SVG existente/cotas_dispensadas.json; os outros
   criam SVG novo e gravam dispensas em scratchpad/dispensas/<lote>.json (coordenador junta).
   19/nov tarde: BLOCO PETROBRAS COMPLETO — 287/287 resumos (P6 22/22, P7 99/99; 4 agentes P6/P7A/P7B/P7C). 1066 resumos,
   462 SVG, 3957 valores com cota, 168 dispensados, cotas_pendentes = 0.
   "conferir" (fonte/figura duvidosa): N-0279 (4.1.1 em colunas), N-0293 (Fig. 3), N-0134 (Figs. A.2/A.3), N-1644 (Figs. 1–3),
   N-1728 (Fig. B.8 embaralhada), N-2344 (fórmula), N-2001 (Charpy "20 °C" → −20?), N-1852 (7.5.2.4, 8.1.8.2, Fig. 11),
   N-1514 (cores tipo 1×2), N-1693 (letra × classe; RTJ), N-2162 (etiqueta 80×160), N-2200 (figuras embaralhadas),
   N-2628/2677 (secagem, cores, brilho UV), N-2630 (pot-life), N-2912 (Atlas/autoclave), N-2377 (rampa "18 °C"),
   N-2737 (margem 2√(D·t)), N-2786 (d/tn de fluxograma), N-2931 (0,7 mm), N-2860 (6 medidas dispensadas → podem ganhar cota),
   N-2934/2935 (rpm, tolerâncias do molde, "4 in² (50,8 mm²)" errado na norma, remissões trocadas na 2935).
   19/nov 16h45: "conferir" REVISADOS contra o PDF (agente) — corrigidos N-0134 (graute ≤ 50 mm, chumbadores Fig. A.2.2),
   N-1514 (tipos 1×2 trocados), N-1693 (tabela de letras; limite era do slip-on), N-2162, N-2931, N-2628, N-2912, N-0293,
   N-1644, N-1852, N-2860 (+6 cotas em mobiliario-recepcao-bancadas), N-2200 (marco, +3 cotas). Erros da própria norma anotados
   (N-2377 18 °C, N-2934 1200 rpm e 50,8 mm², N-2935 10.2.3 g). FECHADOS (15/dez): N-2001 "20 °C" = erro provável da norma (página renderizada, anotado),
   N-2200 placas tipo I/II/III + marco quilométrico (+25 cotas no SVG duto-faixa-sinalizacao-marcos; Fig. A.5.2 "55" = 550, erro da norma),
   N-1728 malha tipo I alterna tiras 25/19 mm (Fig. B.1), coroa A×B. N-2911 (tipo II ≤ 15 mm, OCR lia < 5), 2913 (Tab. A.1 por condição;
   cond. 19 2 MPa provável erro), 2918 (itens 11.1.3.4–6), 2939 (Anexo B) conferidos no PDF → lista "conferir" ZERADA.
   ACERVO T: BLOCO A IMPORTADO (23/nov, commit e97e9eb): 215 normas (ABNT 154, API 27, NORSOK 13, NR 9, DNV 6+GLND, ISO 4,
   IEC 1) em ferramentas/docs_acervo_a.py (10 fichas-fonte); 132 com OCR (NBR-10443/11389/5884/6148/NB-1367 de texto ruim).
   No acervo há edições mais novas de ISO 4014, API RP 520 I e API 653 (não trocadas).
   BLOCO A COMPLETO (30/nov): 215/215 resumos — A1 56 (f50985d, +33 SVG), A2 57 (f7a8b08, +31), A3 55 (9339750, +52),
   A4 47 (+25). 1281 resumos, 582 SVG, cotas_pendentes = 0, --svg vazio. 1 agente por vez (pedido 24/nov).
   "conferir": sobretudo tabelas ilegíveis de ABNT escaneadas (NBR 10443, 11389, 9191, 6323, 15708-6, 12712, 13133, PE 14463–
   14473, 11768, 5884, 14787, 13231) e API/NORSOK com cópia ruim (API 526/598/12F/12J, RP 550/552, M-101, DNV-ST-N001 DAF);
   NBR 7501 −150 °C (sinal perdido); NR-30-A2 "2,40 m (dois metros e sessenta)" erro da norma. Detalhe = nota de cada valor.
   SSPC IMPORTADO (30/nov, 645f23b): 170 normas (PDFs escaneados → OCR local; texto em 2 colunas intercalado) em docs_sspc.py.
   >>> RETOMAR AQUI: resumos SSPC, 1 agente por vez — S1 FEITO (33, +18 SVG sspc-*; erros da norma anotados em SP-8, AB-1, GUIDE-9, TU-2, SP-COM), S2 FEITO (37, +4 SVG; lido por palavras-chave → itens às vezes genéricos; erros de conversão nas Paints 26/29/32/33), S3 FEITO (45, +3 SVG sspc-ps-sistema-demaos, casco-navio, metalizacao; divergências PS-COM × PS anotadas),
   S4 FEITO (55 gpp, +13 SVG; conferir 27.1 exemplo MACT 20 000 gal × 10 t, 27.2 linha do cromo D007 ilegível; erro da norma 27.1 4,3 lb/gal ≠ 620 g/L) → SSPC COMPLETO 170/170.
   ASME RESTANTE IMPORTADO (04/dez): 39 normas em ferramentas/docs_asme_acervo.py (A112 hidrossanitário 29 com OCR, B31.1-2012,
   B16.3, B16.39, B36.19M, SA-278, PTC 22/46, 3977-1, 3287, V&V 10); descartes (BPVC 2013 = edições mais novas não trocadas,
   B36.10M-2004 idem, partes avulsas do IX) em EXCLUIDOS. LOTE M1 FEITO (39 resumos, 532 valores, 243 com cota, +13 SVG; "conferir": OCR das A112, PTC 46 Tab. 1.1/3.2; erro da norma
   B16.3 Tab. 3 NPS 3/8 H = 35,8 mm). ASTM IMPORTADA (04/dez): 657 normas em ferramentas/docs_astm.py (8 fichas-fonte: materiais 186,
   tubulacao-conexoes-valvulas 70, fixadores 45, solda 52, ensaios-inspecao 83, estruturas-seguranca 49, corrosao-pintura 52, geral 120;
   109 com OCR); fora: 198 com ASME SA/SB/SF idêntica + 24 cópias. T1 FIXADORES FEITO (45, 584 valores, 340 com cota, +17 SVG; erros da norma: F1852 Tab. 4 0,266→0,226 in²,
   F879 Tab. 3, A761 7.4.2). T2 TUBULAÇÃO FEITO (70, 1012 valores, 649 com cota, +21 SVG; muitos erros de conversão da norma anotados).
   T3 SOLDA FEITO (52, 887 valores, 571 com cota, +15 SVG).
   T4 ESTRUTURAS FEITO (49, 689 valores, 363 com cota, +19 SVG).
   T5 CORROSÃO FEITO (52, 699 valores, 401 com cota, +7 SVG).
   T6 ENSAIOS FEITO (83, 947 valores, 507 com cota, +38 SVG). Títulos das 109 ASTM com OCR corrigidos (vinham do catálogo/OCR sujo).
   T7a MATERIAIS 1/4 FEITO (47: A2…A417, 714 valores, 404 com cota, +8 SVG).
   T7b FEITO (47: A421…A650, 601 valores, 303 com cota, +7 SVG).
   T7c FEITO (47: A659…A853, 823 valores, 452 com cota, +12 SVG).
   T7d FEITO (45, 695 valores, 397 com cota, +8 SVG) → materiais 186/186.
   T8a FEITO (40, 670 valores, 240 com cota, +7 SVG).
   T8b FEITO (40, 651 valores, 412 com cota, +26 SVG).
   T8c FEITO (40, 474 valores, 204 com cota, +22 SVG) → ASTM COMPLETA 657/657 (04–05/dez). 2147 resumos, 833 SVG.
   ACERVO T: BLOCO B IMPORTADO (07/dez): 41 normas em ferramentas/docs_acervo_b.py (7 fichas-fonte: ABS MVR 2022 partes 1/3/5AB/5C1/5C2/5D/6/7,
   AISC 360-22, IMCA LR 006, HLEF, WSTDA RS-1, AWS A3.0/A4.2, ABENDI NA-001, LR MQPS, ASQ Z1.4, MSS SP-55/95/97, JIS B2220, BS 1873,
   ISA 5.1/75.11/75.17, ARI 560, NFPA 15, OHSAS 18001/18002, SA 8000, ANP NT 10/2023, IEEE C2, SI 9ª ed., CNEN 8); 12 com OCR;
   completar/acervo_b_escaneadas.json (105 págs.; tabelas da Z1.4 de lado, sem girar). referencias/ocr/MSS-SP-71.pdf é na verdade
   projeto ABNT de válvula de retenção (não importado). RESUMOS DO BLOCO B FEITOS (07/dez): 41 resumos, 573 valores (376 com cota),
   +29 SVG (<!--AB-->); ABS MVR cobertas nas 6–10 seções de maior uso. "conferir": tabelas ilegíveis de MSS SP-95/97, JIS B2220,
   ANSI Z1.4, ARI 560; NFPA 15 Tab. 6.3.2.2.2 "4967 mm" (14 ft = 4267 mm, erro da norma?); BS 1873 47,9 × 57,9 mm; ISA 5.1 balão
   11 × 10,5 mm; células mescladas das ABS MVR 5AB/5D/6 e itens só no nível de seção (5C-10-4, 5C-13, 5C-5-6, 5D-2-3/7-3, 3-2-16).
   BLOCO C = SPECS DE CLIENTE (Petrobras I-ET/ET/diretrizes, SBM, Gran andaimes, MODEC, Equinor; ~398 arquivos): usuário autorizou (07/dez)
   SÓ CAMADA LOCAL — nada no repo público (nem título em normas.json, nem resumo). MECANISMO PRONTO (07/dez): fichas-fonte em
   ferramentas/local/docs_*.py (gerar_docs as acha e grava as normas em conteudo/normas_local.json), resumos em conteudo/resumos_local/
   (só podem usar SVG genérico nosso; nada de nome/código de cliente em esquemas/), tudo no .gitignore; ferramentas/registro.py
   (carregar_normas = público + local) usado por build/separar_normas/info_normas/extrair_textos/completar_escaneadas/conferir;
   build tira normas/resumos/catálogo locais do dados.js; verificar --publico acusa id/PDF local em arquivo versionável.
   07/dez (decisão do usuário): o que JÁ estava público também saiu — as 2 specs Equinor das fichas de escada/guarda-corpo foram para
   normas_local.json + resumos_local/; seus requisitos/figuras/notas/perfis de calculadora estão em conteudo/fichas_local/<ficha>.json
   (complemento que o build junta SÓ na camada local: itens com "_pos", "mesclar" p/ dicionários, "resumo_extra"); entradas de
   completar/ dessas normas em conteudo/completar_local/; catálogo do acervo dividido: catalogo.json (público) × catalogo_local.json
   (specs de cliente + PDFs importados como norma local; `python -P ferramentas/catalogar.py --separar` refaz a divisão — rodar
   depois de importar norma local). O histórico do git ainda contém o que foi publicado antes. Livros/catálogos: sem decisão.
   BLOCO C IMPORTADO (07/dez, só local): 168 specs de cliente em ferramentas/local/docs_cliente_*.py (7 fichas-fonte: Petrobras
   tubulação 30 + projeto 34, SBM 35, MODEC 25, Equinor 24, Gran 20); normas_local.json = 170 (com as 2 Equinor); 18 com OCR;
   PDFs reunidos em referencias/cliente/; 296 páginas de desenho inteiras (ferramentas/local/completar_cliente.json). Folhas de classe
   de tubulação sem legenda "Table" ficaram com 0–1 recorte (conteúdo no texto completo). Resumos LOCAIS (conteudo/resumos_local/,
   dispensas em cotas_dispensadas_local.json): C1 Petrobras FEITO (07/dez, 64 resumos, 1 504 valores, 619 com cota, +12 SVG genéricos
   <!--C1-->; "conferir" nas notas — cópias ruins/OCR, tabelas em imagem); C2 SBM+MODEC FEITO (07/dez, 60 resumos, 1 470 valores, 930 com cota,
   +5 SVG <!--C2-->; specs de tubulação do mesmo cliente divergem entre si — anotado nas notas); C3 Equinor+Gran FEITO (09/dez, 44 resumos; as 20 Equinor finais: 561 valores, 349 com cota; +11 SVG <!--C3--> genéricos;
   34 dispensas locais; "conferir": divergências entre as 2 specs de estrutura offshore (Charpy, grating, anodos), erros de conversão
   da própria spec em isolamento/material de tubulação, valores de OCR nas notas gerais) → BLOCO C COMPLETO 170/170 (só local).
   BLOCO D (09/dez) = últimos novos do acervo T: — ferramentas/docs_acervo_d.py: MSS SP-70/71/72/82/85 (traduções PT em .doc →
   PDF pelo Word COM em referencias/acervo-d/) e NR-07 (redação ANTIGA, pré-2020); 6 resumos (178 valores, 56 com cota) + 6 SVG <!--D-->.
   Descartados (motivo em EXCLUIDOS): MB 3472, ABENDI DC/PR (administrativos), ABS MVR Part 2 2022 (temos ABS-MW-2-2023), IMCA SEL 019,
   DNV-OS-H206 (→ ST-N001), DIN 3015 (catálogo STAUFF), DIN 7168, NORSOK L-001 (HTML 1999), IACAS Guide 40 (fragmento).
   Com isso, o que resta do catálogo não importado são cópias/edições superadas/SA-equivalentes, livros e catálogos de fabricante (sem decisão).
   "conferir": SP-70/71 10,4 × 10,3 bar; SP-82 nota (1) 10⁻³ → 10⁻⁵; SP-71 2004 (projeto ABNT mais novo, escaneado) não importada.
   (antigo) >>> RETOMAR: triagem do RESTO do acervo T: (catálogo ainda lista 1370 não importados, mas muitos são cópias/edições
   superadas/equivalentes já cobertas: Petrobras 230, ASTM 200 = SA/cópias, SSPC 65, ASME 58 = EXCLUIDOS). Novos de fato:
   ABNT ~171 (conferir contra bloco A), specs de cliente SBM 66/Gran 65/MODEC 59/Equinor 32, CNEM 23, OHSAS 14, AISC 10,
   ISO 12, ABS 11, API 10, livros 58, catálogos de fabricante. Mesmo pipeline
   (docs_<bloco>.py → normas.json → gerar_docs → separar_normas → info_normas → extrair_textos → indexar_textos → build),
   depois resumos por lote, 1 agente por vez.
   Commit + push ao fim de cada lote (só caminhos próprios).
4. Backlog antigo (baixa prioridade; detalhes em HISTORICO.md): ficha vaso-pressao migrar de VIII-1 2001 para 2007; UCS-66, UG-37;
   B16.9/B16.11/B36.19M; NR-13 tubulações; ISO 4759/4042; MSS SP-44, API 6AF; NBR 6409/ISO 1302; IPE/W/cantoneiras; composição
   química das specs SA/SB; aba "Acervo" no site; fichas de pintura (N-xxxx/SSPC) e andaime.
