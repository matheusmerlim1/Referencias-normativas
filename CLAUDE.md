# Projeto Uva — Buscador de normas com valores

Página web de consulta de normas técnicas. O engenheiro busca um assunto (ex.: "escada") e vê, **sem abrir o PDF**, quais normas se aplicam e os **valores, cotas, tolerâncias e notas** necessários para projetar e construir — cada valor com a norma e o item de origem, e desenho próprio com a cota destacada.

- Repositório PÚBLICO: https://github.com/matheusmerlim1/Referencias-normativas (branch `main`, autor git matheusmerlim1).
- Site publicado (GitHub Pages, camada pública): https://matheusmerlim1.github.io/Referencias-normativas/
- Local: `index.html` com duplo clique carrega `dados/dados_local.js` (completo) se existir; `?publico=1` força a camada pública.
- **De onde continuar: seção "PRÓXIMOS PASSOS" no fim deste arquivo.** Diário completo (08/out–15/dez, todos os lotes): `HISTORICO.md`.

Autor: Matheus (Friplan). Projeto anterior relacionado (só busca de texto em PDF): `P:\Matheus\ferramenta_busca_pdf`.

## Regras do projeto
- **DADOS DE TESTE (10/dez/2026, pedido do usuário):** sempre que fizer um teste, analisar o resultado e ele não for mais
  ser usado, pode APAGAR os dados gerados (saídas, modelos, logs, temporários) sem perguntar. Antes, confirmar que nenhum
  teste/ferramenta usa o caminho (grep). Nunca apagar entradas/fixtures dos testes, entregáveis nem pastas somente leitura.
- **MEMÓRIA (29/out/2026, pedido do usuário):** o projeto usa no MÁXIMO 1/6 da RAM disponível. Antes de rodar algo pesado
  (OCR, extração, pools, agentes), ver `python -P ferramentas/recursos.py [MB_por_processo]`; scripts paralelos usam
  `from recursos import procs` → `mp.Pool(procs(MB))` (info_normas.py já usa). Agentes: até 2 em paralelo (04/dez), sem conflito de arquivos.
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
assets/figuras/esquemas/   desenhos PRÓPRIOS SVG com grupos id="cota-<nome>" (PÚBLICO; 1 129 arquivos)
assets/figuras/docs|tem|asme-ii/, assets/figuras/*.png   recortes/páginas das normas (LOCAL, .gitignore)
conteudo/resumos/<slug>.json  resumo PRÓPRIO por norma (2 192 públicos + 170 locais em conteudo/resumos_local/; slug = nome da ficha de norma, ex. norma-nr-12) (PÚBLICO)
conteudo/completar/*.json  listas de auditoria aplicadas por completar_escaneadas.py (páginas a acrescentar/excluir/girar/forçar; texto_fonte.json)
dados/textos/, dados/busca/  texto completo por norma e índice de busca (LOCAL; extrair_textos.py / indexar_textos.py)
HISTORICO.md               diário detalhado de tudo que foi feito (08/out–15/dez/2026)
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

## ESTADO ATUAL (15/dez/2026)
- **2 394 fichas** = 31 TEMÁTICAS (curadas, públicas) + 2 363 de NORMA (`norma-*.json`, geradas, locais); 43 111 requisitos (18/dez).
- **2 363 normas** = 2 193 públicas (normas.json) + 170 specs de cliente (normas_local.json, só local). Blocos importados:
  referencias/ (779), Petrobras N-xxxx (287), acervo T: bloco A (215 ABNT/API/NORSOK/NR/DNV/ISO), SSPC (170), ASME restante (39),
  ASTM (657), bloco B (41: ABS MVR, AISC 360, MSS, ISA, AWS, OHSAS, CNEN…), bloco D (6: MSS SP-70/71/72/82/85, NR-07 antiga),
  bloco C (170 specs de cliente — Petrobras I-ET, SBM, MODEC, Equinor, Gran — SÓ LOCAL).
- **Resumos próprios: 2 362** (2 192 públicos em conteudo/resumos/ + 170 locais em conteudo/resumos_local/) — toda norma tem resumo
  e desenho, exceto AISC-SHAPES-15 (banco de perfis, sem texto).
- **1 129 SVG próprios**; 14 650 valores com cota; 407 dispensados (sem geometria, cotas_dispensadas.json). `cotas_pendentes.py`,
  `--svg` e `--sem-desenho` = vazios. Fase "desenho dedicado por norma" ENCERRADA (lote 27; restam só normas com < 5 cotas).
- Lista "conferir" (itens duvidosos da fonte) ZERADA (15/dez). Erros da própria norma ficam anotados na `nota` do valor.
- Catálogo do acervo: 4 822 documentos (3 459 públicos em catalogo.json + specs em catalogo_local.json). Do que não foi
  importado, restam cópias/edições superadas/equivalentes SA, **livros e catálogos de fabricante (sem decisão do usuário)**.
- `build.py` OK; `verificar_autossuficiente.py --publico` = 0. Sem `--publico`: 1 erro (AISC-SHAPES-15 sem texto completo).
- Tamanhos: dados/dados.js público 23,6 MB; dados_local.js 56,7 MB; assets/figuras 711 MB (quase tudo local); referencias/ 9,3 GB.
- Diário de todos os lotes (cotas 1–7, desenhos 8–27, Petrobras P1–P7, acervo A/B/C/D, SSPC S1–S4, ASME M1, ASTM T1–T8):
  `HISTORICO.md`. Commits recentes: c11dea9 lote 27 · 058bd33/7e96dcb "conferir" fechados.

### Mecanismos em uso (saber antes de mexer)
- **Camada local de specs de cliente** (decisão do usuário 07/dez): nada de cliente no repo — nem título em normas.json, nem resumo,
  nem nome/código em esquemas/. Fichas-fonte em `ferramentas/local/docs_*.py` (gerar_docs as acha e grava em normas_local.json);
  resumos em `conteudo/resumos_local/` (só SVG genérico nosso; dispensas em cotas_dispensadas_local.json); complementos de fichas
  temáticas em `conteudo/fichas_local/<ficha>.json` (itens com "_pos", "mesclar", "resumo_extra"; o build junta só no local);
  `conteudo/completar_local/`. `ferramentas/registro.py` (carregar_normas = público + local) é usado por build/separar_normas/
  info_normas/extrair_textos/completar_escaneadas/conferir. Depois de importar norma local: `python -P ferramentas/catalogar.py --separar`.
  O histórico do git ainda contém o que foi publicado antes de 07/dez.
- Fichas-fonte por bloco: docs_petrobras.py, docs_acervo_a.py, docs_sspc.py, docs_asme_acervo.py, docs_astm.py, docs_acervo_b.py,
  docs_acervo_d.py (descartes com motivo em EXCLUIDOS). Pipeline de importação: docs_<bloco>.py → normas.json → gerar_docs →
  separar_normas → info_normas → extrair_textos <ids> → indexar_textos → build; depois resumos por lote.
- gerar_docs: Petrobras fora da regra "norma curta" (quadro de cabeçalho em toda página). N-1758/1728/2200/0108/1742 têm fonte
  subset deslocada nas figuras (legendas embaralhadas: ASCII +29, acentos na ordem Mac).
- No acervo há edições mais novas de ISO 4014, API RP 520 I, API 653, BPVC 2013, B36.10M-2004 (não trocadas).
- build.py RECUSA SVG com XML inválido ('<'/'&' solto em rótulo).

## PRÓXIMOS PASSOS (continuar daqui)
O trabalho de cobertura está COMPLETO (tudo importado tem resumo, desenho e cota).
**FASE ATUAL (15/dez, pedido do usuário): FICHAS TEMÁTICAS NOVAS para melhorar a busca** — 1 curador-normas por tema, 2 em
paralelo; valores conferidos com texto_norma.py (resumos = mapa), só SVG próprio, sem norma de cliente; coordenador junta
sinônimos (conteudo/sinonimos.json, 1 grupo por linha), build, --publico, olha SVG novos, commit + push por lote.
   - Lote T1 FEITO (7386977): pintura-revestimento-anticorrosivo (120 req.), end-inspecao-solda (129 req.).
   - Lote T2 FEITO: valvulas (175 req.; PSV RP 520/521/526, N-2368, fogo 607/6FA, marcação; API 527 NÃO está no acervo),
     tanque-armazenamento-atmosferico (220 req.; N-0270, API 650/653/2000, NR-13, N-1822/1888; NBR 17505 NÃO está no acervo —
     bacia/afastamentos sem valor). Agentes em 2º plano morrem quando o claude-swap troca de conta → pedir que GRAVEM A CADA GRUPO
     e relançar só para "terminar" a ficha parcial.
   - Lote T3 FEITO: galvanizacao (154 req.; A123/A153/A385/A780, NBR 6323/7397–7400, DIN 267-10, SSPC GPP-21/22, N-1021),
     combate-incendio (158 req.; N-1203, NBR 12693/17240/9441/13434, NFPA 15, N-1756, API RP 14G). Fora do acervo: NBR 10897/
     NFPA 13, NBR 10898, NBR 13714, ISO 1461/10684, ASTM F2329/B633/B695.
   - Lote T4 FEITO (18/dez): isolamento-termico (188 req.; N-0250/0442/0550/0894/0896/1618/0013, NBR 8994, API 510/570,
     ASTM F683, ABS MVR), protecao-catodica (152 req.; DNV-RP-B401, N-1493/1935/2238/2298/2608/2680/2838, ASTM A972/F1182,
     SSPC GPP-16.2); +1 SVG, 37 grupos de sinônimos.
   - Lote T5 FEITO (22/dez): andaime (282 req.; NBR 6494/7678/9061, NR-18/34, SSPC-PA-3/GPP-5.2, N-2910; fora do acervo:
     EN 12810/12811/74/1004/1808, BS 5973/TG20, OSHA 1926 L — sem classe de carga kN/m² nem torque de braçadeira),
     aterramento-spda (258 req.; NBR 5419:2005, 5410, 15749/15751, 14039, IEEE C2, IEC 60079-14, N-0300/1600/1997/2039;
     categoria nova "Elétrica e instrumentação"; fora do acervo: NBR 5419-1..4:2015, IEC 62305, IEEE 80/81/142, NFPA 780/77,
     API RP 2003, IEC 60079-32-1, NBR 7117/13571/16254); +3 SVG, 53 grupos de sinônimos (180 no total).
     No acervo T: há manuais de fabricante de andaime (`00 - Miscellaneous\Andaime tubular equipado\`) — aguardam decisão sobre catálogos.
   - Lote T6 FEITO (22/dez): area-classificada (128 req.; N-2918, NBR IEC 60079-0/10/14, API RP 505, NR-10/20; fora do
     acervo: NBR IEC 60079-10-1/-10-2/-17), tratamento-termico-solda (174 req.; B31.3, AWS D1.1, VIII-1 UCS-56/UW-40, N-0133;
     fora do acervo: AWS D10.10, API RP 582/934; API 510/570, ASME I e B31.1 existem e não foram usados); 0 SVG novo
     (falta esquema próprio de TTAT local SB/HB/GCB + termopares); 198 grupos de sinônimos.
   - Lote T7 FEITO (23/dez): teste-pressao (258 req.; N-0115/2688/0268/1823/1593, B31.1/3/4/8, VIII-1/2 2007, ASME I/V,
     API 510/570/650/653, RP 1110, NR-13; +2 SVG arranjo/patamares; ASME PCC-2 2011 está no acervo T: e não foi importada —
     tem energia armazenada/distância segura do pneumático), tratamento-termico-solda ampliada 174 → 335 req. (ASME I PW-38/39,
     B31.1 131/132, API 510/570, N-0115/2163/1438/2301; 4 tabelas P-No.; +1 SVG ttat-local-faixas-termopares); 210 grupos de sinônimos.
   - ASME PCC-2-2011 IMPORTADA (23/dez; ficha-fonte asme-acervo-pcc2 em docs_asme_acervo.py, id ASME-PCC-2-2011, lida direto
     do T:; 84 figuras; texto completo; resumo 34 seções/331 valores + 3 SVG pcc2-*; 59 dispensas de cota). A ASME-PCC-2 (2022,
     só sumário) continua cadastrada. teste-pressao ganhou +77 req. da PCC-2 (Art. 5.1, Ap. II–IV: energia armazenada, TNT,
     distância segura, Tabela III-1) → 335 req. Erros da edição 2011 anotados nas notas (alívio pneumático "greater", "1:1",
     peso do solo 2 000 kN/m³, numeração da Tabela 1).
   - Lote T8 FEITO (23/dez): qualificacao-soldagem (248 req.; ASME IX 2007, AWS D1.1, API 1104, N-0133/2301/1859, NBR 14842,
     LR-MQPS, NORSOK M-101/601, DNV-OS-C401, API RP 582 — a RP 582 ESTÁ no acervo; fora: ISO 9606-1/15614-1/15609, EN 287/288,
     AWS B2.1/QC1, N-2941), suporte-tubulacao (251 req.; N-0057 Anexo B vãos (4 tabelas), B31.1 Tab. 121.5, N-1758, B31.3, N-0115,
     ASTM F708; fora: MSS SP-58/69/89/127, EN 13480-3); +2 SVG (posições 1G–6G/1F–4F, pendural/molas); 247 grupos de sinônimos.
   - Lote T9 FEITO (23/dez): juntas-gaxetas (223 req., 11 tabelas; B16.20 R/RX/BX/encamisada/kammprofile, B16.21, N-1693/0115/
     0120/2931, API 6A, L-005 anel IX, MSS SP-6, API 602 gaxeta de haste; erro B16.20-2012 Tab. 9 "±13 mm" = ±0,13),
     aperto-parafusos-flange (256 req.; SA-193/194/320/453, B16.5/B16.47/B31.1/B31.3, VIII-1 Ap. 2 m/y + Ap. S, F704,
     N-0115 Anexo G, N-1693, L-005, API 6A Tab. H.1 torque, API 510/570); +3 SVG; 264 grupos de sinônimos. Fora do acervo:
     ASME PCC-1 (N-0115 remete ao Ap. O dela), NBR 5893, EN 1514/1591-1, API 622/624, ISO 15848-1, B18.31.2.
     Categoria "Tubulação" (flange-asme-b16-5 + estas 2) × "Tubulação e flanges" (demais) — unificar?
   - Fila (sugestão): levar a API RP 582 para tratamento-termico-solda; N-0076 Anexo E (estojos) não saiu no texto extraído.
   - `referencias/` só sai depois que tudo for extraído e aproveitado ao máximo (decisão do usuário 15/dez).
   - NBR 8404/5427 ganharam páginas inteiras (conteudo/completar/nbr8404_5427.json).
Opcional depois:
1. **Avisos do build "coluna sem cota" (133 tabelas)** — quase todos colunas não geométricas (Schedule, Massa kg/m, Identificação,
   A/Ix/Sx/rx/J/Cw, Nº do anel) em tubulacao-processo, perfis-laminados, lingadas, flange. Fazer o build ignorar essas colunas;
   olhar as que podem ter cota ("Gabarito WGi (mm)", "t — parede de projeto (mm)").
2. **AISC-SHAPES-15 sem texto completo** — único erro do verificador local: registrar exceção (é banco de dados) ou gerar texto
   da planilha. `referencias/` (9,3 GB) só sai após extração máxima — **o usuário decide**. Sem ela param as ferramentas
   que leem PDF (gerar_docs, recortes, info_normas, extrair_textos, crop, dump, ocr).
3. **Decisão do usuário**: importar livros e catálogos de fabricante do acervo T:? (únicos não decididos do catálogo).
4. Backlog antigo (baixa prioridade): ficha vaso-pressao migrar de VIII-1 2001 para 2007; UCS-66, UG-37; NR-13 tubulações;
   ISO 4759/4042; MSS SP-44, API 6AF; NBR 6409/ISO 1302; IPE/W/cantoneiras; composição química das specs SA/SB; aba "Acervo"
   no site; trocar edições superadas pelas mais novas do acervo (ver acima).


Rotina de commit: `python ferramentas/build.py` → `python -P ferramentas/verificar_autossuficiente.py --publico` (0) →
`git status` (só camada pública; o usuário às vezes tem OUTRAS sessões editando o projeto ao mesmo tempo → `git add` só dos
seus caminhos, nunca `git add -A`, e confira com ListAgents) → commit terminando em "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" → `git push origin main`.
Push dá 403 "denied to mraFriplan" (o gerenciador de credenciais guarda a conta do FriFlow) → empurrar com a conta do gh:
`git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin main` (gh ativo = matheusmerlim1).
Agentes: até 2 em paralelo sem conflito de arquivos (04/dez), respeitando 1/6 da RAM; o usuário pede economia de créditos.
