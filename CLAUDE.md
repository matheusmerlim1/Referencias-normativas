# Projeto Uva — Buscador de normas com valores

Página web de consulta de normas técnicas. O engenheiro busca um assunto (ex.: "escada") e vê, **sem abrir o PDF**, quais normas se aplicam e os **valores, cotas, tolerâncias e notas** necessários para projetar e construir — cada valor com a norma e o item de origem, e desenho próprio com a cota destacada.

- Repositório PÚBLICO: https://github.com/matheusmerlim1/Referencias-normativas (branch `main`, autor git matheusmerlim1).
- Site publicado (GitHub Pages, camada pública): https://matheusmerlim1.github.io/Referencias-normativas/
- Local: `index.html` com duplo clique carrega `dados/dados_local.js` (completo) se existir; `?publico=1` força a camada pública.
- **De onde continuar: seção "PRÓXIMOS PASSOS" no fim deste arquivo.** Diário completo de 08–30/out: `HISTORICO.md`.

Autor: Matheus (Friplan). Projeto anterior relacionado (só busca de texto em PDF): `P:\Matheus\ferramenta_busca_pdf`.

## Regras do projeto
- **DADOS DE TESTE (10/dez/2026, pedido do usuário):** sempre que fizer um teste, analisar o resultado e ele não for mais
  ser usado, pode APAGAR os dados gerados (saídas, modelos, logs, temporários) sem perguntar. Antes, confirmar que nenhum
  teste/ferramenta usa o caminho (grep). Nunca apagar entradas/fixtures dos testes, entregáveis nem pastas somente leitura.
- **MEMÓRIA (29/out/2026, pedido do usuário):** o projeto usa no MÁXIMO 1/6 da RAM disponível. Antes de rodar algo pesado
  (OCR, extração, pools, agentes), ver `python -P ferramentas/recursos.py [MB_por_processo]`; scripts paralelos usam
  `from recursos import procs` → `mp.Pool(procs(MB))` (info_normas.py já usa). No máximo 1 agente por vez.
- **REPOSITÓRIO PÚBLICO NO GITHUB (28/out/2026, pedido do usuário):** nada protegido por direito autoral das normas vai para o repo.
  CAMADA PÚBLICA (versionada): código (index.html, assets/app.js/style.css, ferramentas/), fichas TEMÁTICAS (valores + norma/item;
  notas escritas por nós), desenhos PRÓPRIOS (assets/figuras/esquemas/*.svg), RESUMOS próprios por norma (conteudo/resumos/<slug>.json),
  normas.json/catalogo.json (metadados), dados/dados.js gerado SÓ com a camada pública.
  CAMADA LOCAL (no .gitignore; o site usa se existir): referencias/, dados/textos/, dados/busca/, conteudo/docs/,
  conteudo/fichas/norma-*.json, assets/figuras/docs/, assets/figuras/tem/, assets/figuras/asme-ii/, assets/figuras/*.png (recortes),
  dados/dados_local.js (build completo).
  - RESUMO de norma = texto REESCRITO por nós (simplificado, sem copiar frases; termos técnicos e valores numéricos podem — são fatos),
    organizado por seção, com os valores/cotas e item. Schema `conteudo/resumos/<slug>.json`:
    `{"id": "<id normas.json>", "titulo": "...", "secoes": [{"titulo": "...", "item": "5.2", "texto": "paráfrase curta",
      "valores": [{"parametro": "...", "valor": "...", "item": "...", "nota": "opcional: leitura da figura, vigência, erro da norma, condição"}], "figuras": ["esquemas/<arquivo>.svg"]}]}`
  - DESENHO PRÓPRIO = SVG feito por nós em assets/figuras/esquemas/ (nunca cópia/traçado de figura da norma), legenda
    "Esquema ilustrativo (não é desenho da norma) — …". Cada cota num grupo `<g id="cota-<nome>" class="cota">…<text>rótulo</text></g>`;
    requisito/valor aponta a cota com `"cota": "esquemas/<arquivo>.svg#<nome>"` → o site mostra o esquema com ESSA cota destacada
    e o valor escrito nela.
  - Imagens de norma (recortes/páginas) NUNCA em fichas temáticas da camada pública — substituir por desenho próprio.
- **SITE AUTOSSUFICIENTE (27/out/2026):** os PDFs de `referencias/` (incl. `referencias/ocr/`) vão ser REMOVIDOS. O site NÃO exibe
  item, página nem link de PDF; todo conteúdo tem de estar no projeto: texto completo por norma (`dados/textos/`, de
  `ferramentas/extrair_textos.py`), recortes PNG (assets/figuras/docs/), páginas com desenho sem título (gerar_docs guarda inteiras),
  figuras/esquemas SVG das fichas temáticas (assets/figuras/esquemas/, assets/figuras/tem/ = cópias fixas de recortes de docs/).
  Busca global no texto completo: `python -P ferramentas/indexar_textos.py` (~15 s; rodar após extrair_textos) → dados/busca/
  (índice invertido por prefixo, 13 MB). `norma`/`item`/`pagina` continuam nos JSON (rastreabilidade interna, validação), mas os TEXTOS das fichas não citam página.
  Ferramentas que leem PDF (gerar_docs, recortes, info_normas, extrair_textos, crop) só funcionam enquanto referencias/ existir.
- **Objetivo é CONSULTA** (tirar dúvidas, o máximo de informação de cada norma). NÃO criar calculadoras novas — o usuário já tem
  ferramentas de cálculo (ex. içamento). As existentes (escada, escada-marinheiro, consulta-tabela) ficam. Esforço vai para
  cobertura: requisitos, tabelas, figuras, definições, notas de conflito. Tags `calc` não são necessárias em fichas novas.
- **Escrever somente dentro desta pasta** (`C:\Users\MatheusPinheiroRapos\Desktop\ENGENHARIA\Projeto Uva`). `T:\ENG\Literature`, `P:\Matheus\...` e demais pastas são **somente leitura** (consulta).
- Todo valor numa ficha sai do texto da norma, nunca de memória, e tem `norma` + `item` + `pagina`.
- `pagina` = página física do PDF (1-based), a mesma que `arquivo.pdf#page=N` abre — não o número impresso no rodapé.
- Valores lidos de figura (e não de texto) são sinalizados no campo `nota`.
- Quando normas divergem, a ficha mostra todas e traz uma nota de `atencao` explicando o contexto de cada uma.

## Estrutura
```
index.html                 site (abre com duplo clique; funciona offline via file://)
assets/app.js              busca, renderização das fichas, calculadoras
assets/style.css           estilos (tema claro/escuro)
assets/figuras/esquemas/   desenhos PRÓPRIOS SVG com grupos id="cota-<nome>" (PÚBLICO; 230 arquivos)
assets/figuras/docs|tem|asme-ii/, assets/figuras/*.png   recortes/páginas das normas (LOCAL, .gitignore)
conteudo/resumos/<slug>.json  resumo PRÓPRIO por norma (779; slug = nome da ficha de norma, ex. norma-nr-12) (PÚBLICO)
conteudo/completar/*.json  listas de auditoria aplicadas por completar_escaneadas.py (páginas a acrescentar/excluir/girar/forçar; texto_fonte.json)
dados/textos/, dados/busca/  texto completo por norma e índice de busca (LOCAL; extrair_textos.py / indexar_textos.py)
HISTORICO.md               diário detalhado de tudo que foi feito (08–30/out/2026)
conteudo/normas.json       registro das normas usadas nas fichas (id, título, edição, órgão, escopo, caminho do PDF)
conteudo/normas_local.json  registro LOCAL (.gitignore) das specs de cliente — ferramentas/registro.py junta os dois
conteudo/fichas/*.json     fichas TEMÁTICAS (uma por tema, curadas à mão) + fichas de NORMA norma-<id>.json ("tipo": "norma", GERADAS — não editar à mão)
conteudo/docs/*.json       fonte das fichas de norma: recortes por documento (gerar_docs.py / gerar_asme_ii.py) — o build NÃO lê
conteudo/normas_info.json  GERADO por ferramentas/info_normas.py — escopo, páginas, definições, referências normativas de cada norma
ferramentas/separar_normas.py  docs/ + normas.json + normas_info.json → conteudo/fichas/norma-*.json (rodar após gerar_docs/info_normas)
conteudo/sinonimos.json    grupos de termos equivalentes para a busca (PT/EN)
conteudo/catalogo.json     inventário deduplicado do acervo T:\ENG\Literature (agente catalogador-acervo)
dados/dados.js             GERADO por ferramentas/build.py — camada PÚBLICA (versionada); dados/dados_local.js = completo (local, .gitignore)
dados/indice.js            GERADO por ferramentas/indexar_referencias.py — títulos de seções/tabelas/figuras por página dos PDFs de referencias/
conteudo/triagem_referencias.json  GERADO por ferramentas/triagem_referencias.py — situação/prioridade de cada documento de referencias/
ferramentas/build.py       valida conteudo/ (fichas, resumos, cotas, SVG) e gera dados/dados_local.js (completo) + dados/dados.js (público)
ferramentas/verificar_autossuficiente.py [--publico]  0 erros = site não depende de referencias/; --publico = nada protegido no que o git versiona
ferramentas/recursos.py    RAM livre e limite de 1/6 (procs(MB) p/ pools)
ferramentas/gerar_docs.py + recortes.py + docs_*.py   recortes de tabela/figura por documento → conteudo/docs/ (config das fichas-fonte em docs_*.py)
ferramentas/completar_escaneadas.py <lista> [--gravar|--limpar]  aplica as listas de conteudo/completar/ (idempotente; rodar de novo se regerar uma ficha)
ferramentas/info_normas.py  escopo/definições/referências → normas_info.json; separar_normas.py → fichas norma-*.json
ferramentas/extrair_*.py, ocr_celulas.py, ocr_lote.py  extratores específicos (B16.5, II-D, OCR célula a célula, OCR em lote)
ferramentas/notas_iid_pt.py  notas da II-D em português (aplicar depois de extrair_iid*.py --gravar, que regrava o inglês)
ferramentas/dump.py        extrai texto de PDF por página (para curadoria)
ferramentas/crop.py        recorta figura de PDF como PNG
ferramentas/ocr.py         gera cópia pesquisável (OCR Tesseract) de PDF escaneado → referencias/ocr/ (mesmas páginas)
ferramentas/conferir.py    confere nº de cada requisito/tabela contra o texto da página citada (revisão barata, sem agente)
.claude/agents/            agentes do projeto (ver abaixo)
```

## Comandos
```
python ferramentas/build.py                                   # validar + gerar dados (rodar após qualquer mudança em conteudo/ ou esquemas/)
python -P ferramentas/verificar_autossuficiente.py --publico  # tem de dar "0 pendência(s)" antes de todo commit
python -P ferramentas/recursos.py 600                         # quantos processos de 600 MB cabem em 1/6 da RAM
python -P ferramentas/texto_norma.py <ID> [pág-ini [pág-fim]]  # texto completo extraído (local) de uma norma, p/ escrever resumo
python -P ferramentas/cotas_pendentes.py [slug…|--svg|--sem-desenho]  # pendências de cota; --svg = esquemas sem uso; --sem-desenho = resumos sem desenho
python -P ferramentas/gerar_docs.py <ficha> --gravar ; python -P ferramentas/separar_normas.py --gravar   # mudar recortes (apagar antes assets/figuras/docs/<ficha>/)
python -P ferramentas/dump.py <pasta_tmp> "<glob do pdf>"     # texto do PDF por página
python -P ferramentas/crop.py "<glob do pdf>" <pág> "x0,y0,x1,y1" 200 assets/figuras/<nome>.png
python -P ferramentas/ocr.py "<glob do pdf>" referencias/ocr/<nome>.pdf [eng|por]   # Tesseract em %LOCALAPPDATA%\Programs\Tesseract-OCR
python -P ferramentas/conferir.py <ficha> <id-norma>           # lista o que não bate (figura/fórmula/OCR → conferir na imagem)
python -P ferramentas/triagem_referencias.py                  # situação dos documentos de referencias/ (rodar após incorporar normas)
python -P ferramentas/indexar_referencias.py                  # índice de títulos por página → dados/indice.js (~3 min)
```
Depois do build, abrir `index.html` no navegador (ou F5 se já aberto).
Skill `lote-norma` (`.claude/skills/`): passo a passo do método barato para incorporar uma norma (índice → dump das páginas → script → build → conferir).

## Schema da ficha (`conteudo/fichas/<id>.json`)
Modelo de referência: `conteudo/fichas/escada-degraus.json`.
```jsonc
{
  "id": "escada-degraus",                 // = nome do arquivo, kebab-case
  "titulo": "Escada de degraus (fixa)",
  "categoria": "Acessos e circulação",    // agrupa no índice do site
  "resumo": "1–2 frases: o que é e o que a ficha cobre",
  "palavras_chave": ["escada", "degrau", "stair", ...],   // PT + EN, sinônimos, termos de campo
  "relacionadas": ["guarda-corpo", ...],  // ids de outras fichas
  "calculadora": "escada",                // opcional; precisa existir em app.js e em CALCULADORAS no build.py
  "figuras": [{ "arquivo": "x.png", "legenda": "...", "norma": "NR-12", "item": "Anexo III, Figura 4", "pagina": 38,
                "grupo": "Degrau (espelho e piso)" }],   // grupo opcional (texto ou lista); sem ele, a figura vai para o grupo cujo requisito cita "Fig. N" da mesma norma
  "requisitos": [{
    "grupo": "Degrau (espelho e piso)",   // seções da ficha, na ordem do projeto
    "parametro": "Altura entre degraus (h) — escada COM espelho",
    "valor": "0,20 m a 0,25 m",           // texto como na norma
    "min": 200, "max": 250, "unidade": "mm",  // numéricos opcionais (dimensões em mm) p/ calculadoras
    "norma": "NR-12",                     // id existente em normas.json
    "item": "Anexo III, 12 d)",
    "pagina": 38,
    "nota": "opcional: exceções, condições, origem em figura"
  }],
  "notas": [{ "tipo": "atencao|info|dica", "texto": "..." }]
}
```

### Tabelas de dados (opcional, para normas tabulares como ASME B16.5)
```jsonc
"tabelas": [{ "id": "b165-cl150-dim", "titulo": "Classe 150 — dimensões", "norma": "ASME-B16.5", "item": "Tabela 8", "pagina": 95,
  "unidade": "mm", "chave": { "classe": "150" },          // agrupa para a calculadora consulta-tabela
  "colunas": ["NPS", "O — Ø externo do flange", ...],    // 1ª coluna = chave da linha
  "linhas": [["1/2", 90, ...], ...], "nota": "...",
  "consulta": false,                                     // opcional: só exibir, fora da consulta (ex. tabela P–T)
  "figuras": ["tem/x.png", "esquemas/y.svg"],            // opcional: desenhos com as cotas (letras = colunas), relativos a assets/figuras/; legenda = a de f.figuras com o mesmo arquivo
  "cotas": { "O — Ø externo": "esquemas/y.svg#O" } }],   // opcional: coluna → cota do SVG (célula/valor mostra o esquema com a cota destacada e o valor); sem entrada, vale a convenção id="cota-<1ª palavra da coluna>" num SVG de "figuras"; build valida e embute o SVG
"calculadora": "consulta-tabela",
"consulta": { "titulo": "...", "rotulos": { "classe": "Classe" }, "linha": "NPS", "ajuda": "..." }
```
O build valida nº de valores por linha = nº de colunas.

## Agentes do projeto (`.claude/agents/`)
| Agente | Quando usar |
|---|---|
| `curador-normas` | Criar ficha nova ou acrescentar uma norma a uma ficha (extrai valores do PDF) |
| `revisor-fichas` | Auditar ficha contra o PDF (valor, unidade, item, página). Só relata, não edita |
| `catalogador-acervo` | Inventariar/deduplicar `T:\ENG\Literature` em `conteudo/catalogo.json` |
| `dev-site` | Interface: busca, layout, novas calculadoras |

Fluxo recomendado para um tema novo: `curador-normas` → `revisor-fichas` → corrigir → `build.py`.
Vários curadores podem rodar em paralelo (um tema cada); só o coordenador edita `normas.json`.

## Acervo (T:\ENG\Literature) — mapa rápido
- `03 - Standards\` — NRs atuais (12, 17, 18, 34, 37), ABS Marine Vessel Rules 2022, ISA 75.x, NBR 15708-6.
- `00 - Miscellaneous\` — ~8.100 arquivos: ASTM, ASME (Sec. II, VIII), API, ABNT, SSPC, AWS D1.1/A2.4, DNV-ST-E273, **Petrobras N-xxxx** (`PETROBRAS\NORMAS`, nomes só com número; títulos no `0 - CATALOGO DE NORMAS PETROBRAS`), specs Equinor (`EQUINOR\`), ABS Ergonomic Notations 2021.
  - Pastas duplicadas: `00 - Miscellaneous\1 - NORMAS\...` ≡ `00 - Miscellaneous\Standards\1 - NORMAS\NORMAS ESTRANGEIRAS\...`.
  - Pastas com "SUPERADO/SUPERADA" = edições antigas.
- `01 - Books\`, `02 - Brochures\` (catálogos de fabricantes), `04 - Work Instruction\`.

## Armadilhas técnicas (Windows)
- `pymupdf.open(caminho)` falha com acentos no caminho → abrir como stream: `pymupdf.open(stream=open(p,"rb").read(), filetype="pdf")` (já feito em dump.py/crop.py).
- Caminhos > 260 caracteres falham: use pastas temporárias curtas para os .txt.
- Passar caminhos com acento por argumento do bash quebra a codificação → passe um **glob** com `*` no lugar do trecho acentuado.
- `python -I` ignora o site-packages do usuário (onde está o pymupdf) → use `python -P`.
- Rodar Python com `PYTHONIOENCODING=utf-8` para imprimir acentos.
- O índice SQLite grande de `P:\Matheus\ferramenta_busca_pdf\indexes` está corrompido; os demais são pequenos — não reaproveitar.
- ABS Ergonomic Notations: os desenhos das figuras ESTÃO no PDF como imagem, em geral no topo da página seguinte à tabela de cotas (ex.: Fig. 3 → pág. 24, Fig. 15 → pág. 37). A página física do PDF é o nº do rodapé + 1.
- Desenhos de engenharia (Equinor/Maersk) costumam ter cotas como vetor sem texto: `get_text()` volta vazio — renderize com crop.py a 200+ dpi e leia a imagem.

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

Rotina de commit: `python ferramentas/build.py` → `python -P ferramentas/verificar_autossuficiente.py --publico` (0) →
`git status` (só camada pública; o usuário às vezes tem OUTRAS sessões editando o projeto ao mesmo tempo → `git add` só dos
seus caminhos, nunca `git add -A`, e confira com ListAgents) → commit terminando em "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" → `git push origin main`.
Agentes: no máximo 1 por vez (RAM); o usuário pede economia de créditos.
