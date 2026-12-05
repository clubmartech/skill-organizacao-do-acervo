# Contexto do projeto — organização do acervo

Esta skill descreve o método (tipo antes de dono, raiz sagrada, índice verdadeiro, regras anti-estrago).
Tudo o que é específico do seu acervo — nomes de pasta, atalhos, pendências — vive no seu índice raiz e
nos campos abaixo do `CONTEXTO-DO-PROJETO.md` (na raiz do projeto, ou no caminho em `CONTEXTO_PROJETO`).
Nunca invente valores: se faltar, pergunte só o que a tarefa atual precisa e ofereça gravar.

## Campos que a skill usa

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
| --- | --- | --- | --- |
| `operacao.indice_raiz` | arquivo-âncora do acervo; a raiz é a pasta que o contém | `INDICE.md` | não (padrão `INDICE.md`; sem ele, a skill propõe criar) |
| `operacao.areas_do_acervo` | áreas de primeiro nível, o que cada uma guarda e a regra de entrada | `marca/` (identidade e mídia), `conteudo/` (publicável), `produto/` (entregáveis), `admin/` (contratos, finanças), `ia/` (skills, agentes, regras), `codigo/` fica fora | sim para decidir destino; sem ele, use a divisão por tipo do `SKILL.md` e proponha |
| `operacao.repositorio_ativos` | onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`) | `ativos/` | não |
| `operacao.polo_de_codigo` | onde mora o software, fora do acervo de documentos | repositório Git da empresa; pasta `~/projetos` | não; sem ele, apenas avise que código não entra no acervo |
| `operacao.gerenciador_segredos` | destino de segredo achado ou novo | 1Password, Bitwarden, cofre cifrado, variáveis do CI | sim ao lidar com segredo; sem ele, pergunte e não grave segredo em lugar nenhum |
| `operacao.regras_do_projeto` | arquivo de regras/guardrails que vence a skill | `REGRAS.md`, `AGENTS.md` | não |
| `mercado.jurisdicao_privacidade` | qual lei decide o que é dado pessoal sensível | LGPD, GDPR, CCPA/CPRA, nenhuma específica | não; sem ele, trate dado pessoal de terceiro como pendência |

## Como descrever o seu acervo (modelo para o índice)

O índice raiz deve ter, no mínimo, estas seções. A skill as usa como fonte; quando índice e skill discordam, o índice vence.

1. **Onde mora o quê** — cada área de primeiro nível, o que guarda e quando um arquivo entra nela.
2. **Atalhos** — tabela "preciso de… → vá para…" (identidade visual, conteúdo publicado, rascunhos por canal, material de ensino, planilhas de gestão, relatórios, referências).
3. **Acervos de apoio** — templates, bases de palavras-chave, bibliotecas de pesquisa, cada um com o índice próprio.
4. **Onde guardar algo novo** — tabela "se é… → vai para…" (rascunho de artigo, post, peça final, imagem gerada, código, relatório, PDF de referência, documento administrativo).
5. **Alertas e pendências** — segredo achado, dado pessoal de terceiro, arquivo solto na raiz, pasta de backup editada, dependências dentro do acervo.
6. **Ambientes e máquinas** — onde a escrita é permitida (por exemplo, só na máquina que hospeda o disco) e onde só se lê.

## Comportamento sem os campos

- **Sem índice nem áreas:** não mova nem renomeie nada. Proponha a divisão por tipo, gere um rascunho do índice e peça aprovação antes de gravar.
- **Sem gerenciador de segredos:** nunca grave o segredo achado em outro arquivo; reporte onde está e recomende rotação.
- **Sem `operacao.polo_de_codigo`:** avise que código não pertence ao acervo e sugira um repositório Git.
