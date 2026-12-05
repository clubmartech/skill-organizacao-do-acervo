---
name: organizacao-do-acervo
description: >-
  Navegar e organizar um acervo compartilhado (drive, repositório de documentos, pasta de projeto):
  onde cada tipo de arquivo vive, onde entra um arquivo novo, índice raiz confiável e as regras que
  evitam estrago — nada solto na raiz, nenhum segredo sincronizado, nada apagado em definitivo,
  drift na raiz como alerta. Inclui acervos de apoio (templates, bases, referências) e padrão de
  nomes. Use para "onde está", "onde salvo isso", "em que pasta", "atualiza o índice", "organiza
  essa pasta", "tem template pronto para", ou ao criar arquivo sem destino óbvio. NÃO use para
  consultar o material-base de ensino ou produto (`acervo-do-curso`) nem operar o site (`site-wordpress`).
license: MIT
metadata:
  author: "Dionatha Rodrigues - Club Martech"
---

<!-- INTERFACE:BEGIN -->
## Interface de entrada e passagem

Consulte [o contrato desta skill](references/interface.md) quando precisar escolher contexto, formato ou encaminhar o resultado. Ele define entrada, saída, limites e relações; o método específico continua abaixo.
<!-- INTERFACE:END -->

## Antes de começar: contexto do projeto

Esta skill se adapta ao seu projeto pelo arquivo de contexto (`CONTEXTO-DO-PROJETO.md` na raiz do
projeto, ou o caminho em `CONTEXTO_PROJETO`). Campos que ela usa: `operacao.indice_raiz`,
`operacao.areas_do_acervo`, `operacao.repositorio_ativos`, `operacao.polo_de_codigo`,
`operacao.gerenciador_segredos`, `operacao.regras_do_projeto`.
Se o arquivo não existir ou faltar um campo necessário, pergunte ao usuário só o que faltar para a tarefa
atual e ofereça gravar no arquivo (modelo em `references/contexto-do-projeto.md`). Nunca invente valores.

# Organização do acervo — achar e guardar no lugar certo

Um acervo compartilhado só funciona enquanto duas coisas são verdadeiras: **todo arquivo tem um lugar previsível** e **o índice diz a verdade**. Esta skill existe para manter as duas. Vale para um drive de empresa, um repositório de documentos ou a pasta de um projeto pessoal.

## Como a skill decide onde algo vai

1. **Primeiro o tipo, depois o dono.** Marca e mídia, conteúdo editorial, material de ensino ou de produto, administrativo, camada de IA e código são áreas distintas. O tipo do arquivo define a área; a pasta dentro da área segue a convenção já existente ali. As áreas do projeto estão em `operacao.areas_do_acervo`; se ainda não existirem, proponha a divisão acima e grave o que o usuário aprovar.
2. **Raiz é sagrada.** A raiz contém só as áreas de primeiro nível e o índice. Qualquer coisa fora disso é segredo, lixo de sistema ou erro — e é sinal para investigar, não para ignorar.
3. **Código não mora no acervo de documentos.** Software, dependências (`node_modules`, `.venv`), builds e caches vão para um repositório ou disco de código (`operacao.polo_de_codigo`). Symlink e milhares de arquivos pequenos quebram a sincronização de drives em nuvem.
4. **Consulte antes de criar.** Templates, bases de dados e bibliotecas de referência já existentes se procuram com `grep` no índice delas antes de qualquer coisa nova ser desenhada.

## Regras que evitam estrago

| Regra | Por quê |
| --- | --- |
| **Nenhum segredo sincronizado** (`.env`, service account, códigos de recuperação, chaves de API) | o drive replica em toda máquina com acesso; segredo exposto exige rotação, não só remoção. Destino do segredo: o gerenciador de segredos do projeto (`operacao.gerenciador_segredos`) |
| **Nada apagado em definitivo** | sem versionamento confiável, apagar é irreversível; use a lixeira do sistema (ou a quarentena do projeto), nunca `rm -rf` |
| **Backups não se editam** | pasta de snapshot é histórico, não área de trabalho |
| **Pasta de descarte sem prazo não existe** | vira acervo paralelo sem curadoria; descarte tem prazo e revisão |
| **Nome de arquivo novo segue a [taxonomia](references/taxonomia-de-nomes.md)** (minúsculas, sem acento nem espaço, data `AAAA-MM-DD` no início quando datado) | nome com espaço e acento quebra URL, upload e script; "final2" não diz qual versão vale |
| **Caminho absoluto nunca em script ou skill** | o mesmo drive monta em usuários e máquinas diferentes; ache a raiz subindo até o arquivo-âncora (o índice) ou leia `PROJETO_RAIZ` |
| **Varredura sempre escopada** | drive em nuvem é lento para `find` na raiz; use área + `-maxdepth` e prune de `node_modules`, `.git`, backups |
| **Leitura livre, escrita sob pedido** | o assistente lê qualquer coisa; escreve no acervo só com pedido explícito sobre arquivo específico |
| **Dado pessoal de terceiro não fica em drive de equipe** | é pendência de privacidade (a lei aplicável vem de `mercado.jurisdicao_privacidade`), não de organização |
| **Aguarde a sincronização** | em drive em nuvem, o disco local pode estar atrás da nuvem; antes de concluir que uma pasta está vazia ou duplicada, confira na interface ou API do provedor |

## Manter o índice

Ao mover ou criar pasta de primeiro ou segundo nível, ou ao resolver uma pendência listada no índice: atualize a seção correspondente **no mesmo dia** e registre o que estava onde, foi para onde e por quê (um manifesto datado por movimentação, em pasta própria; o índice guarda só o estado atual, o histórico mora nos manifestos). Índice desatualizado é seguido com confiança — pior que índice inexistente. Quando índice e skill discordarem, o índice vence e a skill se corrige.

Sem índice ainda? Gere um: varra as áreas de primeiro nível com profundidade limitada, liste o que cada uma guarda e a regra de entrada, e marque as pendências (segredo, dado pessoal, arquivo solto). Nome sugerido: `INDICE.md` na raiz (configurável em `operacao.indice_raiz`).

## Acervos de apoio — consulte antes de criar do zero

Todo projeto maduro acumula bibliotecas que valem mais que um arquivo novo: templates (de e-mail, de workflow, de documento), bases de palavras-chave ou de dados, bibliotecas de pesquisa e relatórios de mercado, referências visuais. Trate cada uma assim:

1. **Tenha um índice por acervo de apoio** (lista por categoria + como a pasta é organizada). Procure com `grep -i "<termo>"` no índice antes de desenhar algo novo.
2. **Marque o que é canônico e o que é intermediário** (`old/`, rascunhos). Só o canônico serve de fonte.
3. **Ao guardar um modelo exportado** (workflow, planilha, container de tag), confira que não veio credencial nem dado pessoal embutido.
4. **Dado de mercado envelhece**: relatório com mais de um ano se confirma antes de citar.
5. **Pesquisa e referência de terceiros** ficam separadas do conteúdo próprio, com fonte e data.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| os campos do contexto que esta skill usa e o que fazer sem eles; como descrever as áreas, atalhos e pendências do seu acervo | [`references/contexto-do-projeto.md`](references/contexto-do-projeto.md) |
| como nomear arquivo, imagem, print, exportação ou pasta nova; checar ou renomear uma pasta | [`references/taxonomia-de-nomes.md`](references/taxonomia-de-nomes.md) · [`scripts/nomes.py`](scripts/nomes.py) |

## Conecta com

| Quando o trabalho for… | Vá para |
| --- | --- |
| Criar, instalar ou verificar skill e agente | [`skills-e-agentes`](../skills-e-agentes/SKILL.md) |
| Consultar o material-base de ensino ou produto | [`acervo-do-curso`](../acervo-do-curso/SKILL.md) |
| Segredo, acesso e dado pessoal encontrados no acervo | [`governanca-e-privacidade`](../governanca-e-privacidade/SKILL.md) |
| Achar template de automação antes de desenhar | [`automacoes-integracoes`](../automacoes-integracoes/SKILL.md) |
| Registrar um fato durável do negócio | [`negocio-loop`](../negocio-loop/SKILL.md) |

Skill da suíte não instalada? Siga o método desta skill sozinho e avise o usuário de qual capacidade ficou sem apoio.

## Guard-rails

Ler, localizar e propor destino: livre. Mover, renomear ou apagar arquivo do acervo, e editar o índice: com pedido explícito. Segredo encontrado não se lê, não se copia, não se transmite — reporta-se. Siga também as regras do projeto (`operacao.regras_do_projeto`), que vencem esta skill quando mais restritivas.
