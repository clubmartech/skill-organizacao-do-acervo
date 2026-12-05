# Taxonomia de nomes — arquivos, imagens e pastas

> Padrão de nome para todo arquivo novo do acervo, e para exportações e saídas de script. É um padrão sugerido: adote-o ou ajuste à convenção do seu projeto, mas escolha um e use sempre. Ferramenta: [`../scripts/nomes.py`](../scripts/nomes.py). Fluxos e nós de ferramenta de automação têm padrão próprio: [`automacoes-integracoes/references/taxonomia-n8n.md`](../../automacoes-integracoes/references/taxonomia-n8n.md) (vale para qualquer iPaaS).

**Por que existe:** nome com espaço, acento e maiúscula vira `%20` e `%C3%A7` em URL e quebra script e upload no CMS. "final2" e "(1)" não dizem qual versão vale, e "Captura de Tela…" não diz o que a tela mostra. O nome também é a primeira busca: com o padrão, `ls | grep crm` acha a peça sem abrir o catálogo.

## 1. Regra-base

1. **minúsculas, sem acento, sem espaço** — só `a-z`, `0-9`, hífen entre palavras;
2. **underline só em sequência** de peça numerada (carrossel do acervo `c61_01.png`);
3. **extensão minúscula e canônica** — `.jpg` (não `.jpeg`/`.JPG`), `.yaml`, `.html`, `.tiff`;
4. **até 80 caracteres** com a extensão;
5. **nada de palavra vaga** — `final`, `novo`, `copia`, `copy`, `untitled`, `sem-titulo`, `(1)`.

## 2. Estrutura

```
[AAAA-MM-DD-]assunto[-variante][-vN][-LxA].ext
2026-03-17-resumo-atendimento.pdf · capa-funil-de-vendas-escuro-v2-1536x1024.webp
```

| Parte | Quando usar | Forma |
| --- | --- | --- |
| data | arquivo datado: relatório, lote, ensaio, registro, print | `AAAA-MM-DD` no início (ordena sozinho) |
| assunto | sempre | 2 a 6 palavras do conteúdo, não do formato ("imagem", "arquivo" não dizem nada) |
| variante | há irmãos do mesmo assunto | `-claro`/`-escuro` · `-en` · `-mobile` · `-sem-texto` · `-9x16` |
| versão | o arquivo anterior continua guardado | `-v2`, `-v3` (o primeiro não leva `-v1`) |
| dimensão | várias saídas do mesmo arquivo | `-1200x630` |

## 3. Por tipo

| Tipo | Padrão | Exemplo |
| --- | --- | --- |
| capa de artigo, verbete, notícia | slug do post no CMS | `o-que-e-crm.webp` |
| cartão de glossário (1200×630) | slug + `-cartao` | `crm-cartao.webp` |
| carrossel ou sequência já catalogada | pasta da peça + `cNN_SS.png` (se o seu catálogo já usa essa regra, ela não muda) | `c61_01.png` |
| carrossel ou peça de rede fora do catálogo | pasta `AAAA-MM-DD-slug/` + `NN-assunto.png` | `00-capa.png`, `01-aries.png` |
| foto | `pessoa-ou-tema-cena[-AAAA-MM-DD][-NNN].jpg` | `ana-silva-palestra-2026-10-03-012.jpg` |
| imagem gerada por IA | `assunto-estilo[-NN].png`, com o prompt no manifesto | `funil-colagem-papel-rasgado-03.png` |
| print de tela | `print-AAAA-MM-DD[-HHMM]-sistema-tela.png` | `print-2026-03-17-1530-painel-lista-de-fluxos.png` |
| logo | `logo-marca-variante-fundo.ext` | `logo-empresa-exemplo-azul-fundo-claro.svg` |
| ícone | `icone-nome[-estilo].svg` | `icone-funil-linha.svg` |
| vídeo | `AAAA-MM-DD-slug-formato.mp4` | `2026-03-17-lancamento-produto-9x16.mp4` |
| áudio, trilha | `assunto-humor-duracao.mp3` | `abertura-energetica-30s.mp3` |
| documento, relatório, PDF | `AAAA-MM-DD-assunto.ext` | `2026-03-17-auditoria-seguranca.pdf` |
| planilha, CSV exportado | `AAAA-MM-DD-fonte-recorte.csv` | `2026-03-17-analytics-origens-30d.csv` |
| exportação de workflow (n8n, Make, Zapier) | `area-nn-assunto-acao.json` | `atd-01-resposta-privada-comentario.json` |
| script Python | importável: `snake_case.py`; linha de comando: `kebab-case.py` ou `.sh` | `exportar_fluxos.py`, `conferir-sync.sh` |
| `.md` da camada de IA ou da documentação | kebab-case; `README`, `INDICE`, `AGENTS`, `CLAUDE`, `SKILL`, `LEIA-ME` em maiúsculas | `taxonomia-de-nomes.md` |

Título, alt text e legenda no CMS continuam no idioma do conteúdo, com acento e maiúscula. Só o **arquivo** e o **slug** seguem o kebab.

## 4. Pastas

- **Acervos numerados** (bibliotecas visuais, kits de curso): `NN-nome-em-kebab` — o número fixa a ordem.
- **Pasta nova** em qualquer drive: kebab-case, substantivo no plural (`capas-de-noticias`, `prints`).
- **Pastas legadas** com acento e espaço **não se renomeiam** enquanto forem citadas em skills, índices, scripts, posts ou planilhas. É exceção histórica, não modelo; renomear exige atualizar todas as referências na mesma operação.
- Prefixo `_` marca pasta ou arquivo de sistema do acervo (`_catalogo/`, `_renomeacoes-*.json`) e fica fora da checagem.

## 5. Ferramenta

```bash
S="<pasta-da-skill>/scripts/nomes.py"   # onde a skill está instalada
python3 "$S" sugerir "Captura de Tela 2026-01-18 às 01.32.00.png"   # → print-2026-01-18-013200.png
python3 "$S" checar <pasta> --recursivo                              # relatório, sem alterar
python3 "$S" renomear <pasta> --recursivo                            # plano (simulação)
python3 "$S" renomear <pasta> --recursivo --aplicar                  # renomeia e grava _renomeacoes-<carimbo>.json
python3 "$S" desfazer <pasta>/_renomeacoes-<carimbo>.json
```

`renomear` se recusa onde o nome é referência: árvore com `_catalogo/` (um catálogo que guarda o caminho de cada imagem, do qual portal e CMS dependem) e pastas de configuração de agentes (`.claude/`, `.agents/`, `.codex/`). A lista é configurável em `NOMES_PROTEGIDAS`; exceções de arquivo em `NOMES_EXCECOES`; limite de caracteres em `NOMES_LIMITE`. Ali o caminho é atualizar a referência junto (catálogo, índice, skill) e só então usar `--forcar`. Conflito ganha sufixo `-2`; nada é apagado.

## 6. Medir a sua situação

Rode `checar <pasta> --recursivo` por área e registre no índice a porcentagem fora do padrão e os problemas mais comuns (maiúscula, espaço, caractere fora de `a-z 0-9 -`, nome acima do limite, prints com nome do sistema). O padrão vale para todo arquivo **novo**. A renomeação do legado é feita por área, com pedido explícito, porque cada área tem quem a referencie: catálogo, índice, posts do CMS, kits. Sempre simule primeiro (sem `--aplicar`) e guarde o manifesto de renomeação para poder desfazer.
