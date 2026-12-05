# organizacao-do-acervo

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Camada de IA**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Navegar e organizar um acervo compartilhado (drive, repositório de documentos, pasta de projeto): onde cada tipo de arquivo vive, onde entra um arquivo novo, índice raiz confiável e as regras que evitam estrago — nada solto na raiz, nenhum segredo sincronizado, nada apagado em definitivo, drift na raiz como alerta. Inclui acervos de apoio (templates, bases, referências) e padrão de nomes.

**Quando usar.** Use para "onde está", "onde salvo isso", "em que pasta", "atualiza o índice", "organiza essa pasta", "tem template pronto para", ou ao criar arquivo sem destino óbvio.

**Quando não usar.** NÃO use para consultar o material-base de ensino ou produto (`acervo-do-curso`) nem operar o site (`site-wordpress`).

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Aponte a pasta ou repositório a organizar e diga se ele tem índice.
2. Peça primeiro um diagnóstico e o plano de movimentação, sem mover nada.
3. Aprove o plano; a skill move com manifesto para desfazer e atualiza o índice no mesmo dia.

## Exemplo

**Pedido ao agente:**

> A pasta compartilhada do meu escritório de contabilidade na Cidade do México tem 400 arquivos soltos, com nomes como 'Captura de Tela 2026-01-18'. Organize sem perder nada.

**O que você recebe:**

Diagnóstico por tipo e por cliente, árvore de destino proposta, lista dos nomes fora do padrão com sugestão de novo nome, manifesto de movimentação reversível, e linha atualizada no índice. Nada apagado: duplicatas vão para uma pasta de revisão.

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`organizacao-do-acervo/` neste repositório ou `~/.claude/skills/organizacao-do-acervo/` depois de instalar):

```bash
python3 scripts/nomes.py sugerir "Captura de Tela 2026-01-18 às 01.32.00.png"
```

## O que vem no repositório

```
SKILL.md
references/
  contexto-do-projeto.md
  interface.md
  taxonomia-de-nomes.md
scripts/
  nomes.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `operacao.indice_raiz` | ver `references/contexto-do-projeto.md` da skill |
| `operacao.areas_do_acervo` | ver `references/contexto-do-projeto.md` da skill |
| `operacao.repositorio_ativos` | onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`) |
| `operacao.polo_de_codigo` | ver `references/contexto-do-projeto.md` da skill |
| `operacao.gerenciador_segredos` | ver `references/contexto-do-projeto.md` da skill |
| `operacao.regras_do_projeto` | arquivo de regras/guardrails do projeto, se houver |
| `mercado.jurisdicao_privacidade` | ex.: LGPD, GDPR, CCPA/CPRA, nenhuma específica |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

| Variável | Obrigatória | Segredo | Para que serve | Como preencher |
| --- | --- | --- | --- | --- |
| `NOMES_EXCECOES` | não | não | arquivos nunca renomeados | soma-se à lista embutida Ex.: `MEU.md`. |
| `NOMES_LIMITE` | não | não | limite de caracteres do nome | padrão 80 |
| `NOMES_PROTEGIDAS` | não | não | pastas que marcam árvore onde renomear quebra referência | padrão _catalogo,.claude,.agents,.codex |
| `PROJETO_RAIZ` | não | não | Raiz do seu projeto. | padrão diretório atual Ex.: `~/projeto`. |

## Requisitos

**Python 3.10+** — os scripts usam só a biblioteca padrão.

## Instalação

```bash
gh repo clone clubmartech/skill-organizacao-do-acervo
cd skill-organizacao-do-acervo
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Em terminal interativo, o `instalar.sh` pergunta cada variável do `.env.example` e grava em
`~/.config/skills/skills.env` (permissão 600); as chaves de API que os scripts sabem ler do Keychain do macOS
podem ir para lá. Para carregar as variáveis em todo terminal:

```bash
echo '[ -f "$HOME/.config/skills/skills.env" ] && source "$HOME/.config/skills/skills.env"' >> ~/.zshrc
```

Prefere à mão? `cp .env.example .env`, preencha e rode `set -a; source .env; set +a` antes dos scripts.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `organizacao-do-acervo` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`acervo-do-curso`](https://github.com/clubmartech/skill-acervo-do-curso)
- [`automacoes-integracoes`](https://github.com/clubmartech/skill-automacoes-integracoes)
- [`governanca-e-privacidade`](https://github.com/clubmartech/skill-governanca-e-privacidade)
- [`negocio-loop`](https://github.com/clubmartech/skill-negocio-loop)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)
- [`site-wordpress`](https://github.com/clubmartech/skill-site-wordpress)
- [`skills-e-agentes`](https://github.com/clubmartech/skill-skills-e-agentes)

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
