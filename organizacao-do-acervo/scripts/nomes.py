#!/usr/bin/env python3
"""Taxonomia de nomes de arquivos e imagens: checa, sugere e renomeia com manifesto para desfazer.

Padrão completo em ../references/taxonomia-de-nomes.md. Só biblioteca padrão.

Configuração opcional (variáveis de ambiente):
    NOMES_PROTEGIDAS   nomes de pasta, separados por vírgula, que marcam uma árvore onde renomear quebra
                       referência (padrão: _catalogo,.claude,.agents,.codex). Árvore que contém uma pasta
                       com esses nomes exige --forcar.
    NOMES_EXCECOES     nomes de arquivo, separados por vírgula, que nunca são checados nem renomeados
                       (somam-se à lista embutida: README.md, INDICE.md, AGENTS.md, SKILL.md...).
    NOMES_LIMITE       limite de caracteres do nome (padrão: 80).

    python3 nomes.py sugerir "Captura de Tela 2026-01-18 às 01.32.00.png"
    python3 nomes.py checar <pasta> [--recursivo] [--pastas] [--exemplos 5] [--json]
    python3 nomes.py renomear <pasta> [--recursivo] [--aplicar] [--forcar]
    python3 nomes.py desfazer <pasta>/_renomeacoes-AAAAMMDD-HHMMSS.json

`renomear` sem --aplicar só mostra o plano. Recusa sem --forcar onde renomear quebra referência:
árvore com catálogo/índice que guarda caminhos (pasta `_catalogo/`) ou pastas de configuração de agentes
(`.claude/`, `.agents/`, `.codex/`), configurável em NOMES_PROTEGIDAS. Nunca apaga nada; conflito ganha
sufixo -2, -3.
"""
import datetime
import json
import os
import re
import sys
import unicodedata

EXCECOES = {"README.md", "INDICE.md", "AGENTS.md", "CLAUDE.md", "SKILL.md", "LEIA-ME.md", "GEMINI.md",
            "CHANGELOG.md", "LICENSE", "Makefile", "Dockerfile"}
EXCECOES |= {x.strip() for x in os.environ.get("NOMES_EXCECOES", "").split(",") if x.strip()}
PROTEGIDAS = [x.strip() for x in os.environ.get("NOMES_PROTEGIDAS", "_catalogo,.claude,.agents,.codex").split(",") if x.strip()]
IGNORAR = {".DS_Store", "Icon\r", "desktop.ini", "Thumbs.db"}
PODAR = {".git", "node_modules", ".venv", "__pycache__", "_lixeira", "_quarentena", "_arquivo", "_arquivo-morto"}
PROIBIDAS = ["final", "finalfinal", "copia", "copy", "novo", "nova", "untitled", "sem-titulo", "teste123"]
EXT_TROCA = {"jpeg": "jpg", "tif": "tiff", "htm": "html", "yml": "yaml"}
LIMITE = int(os.environ.get("NOMES_LIMITE", "80"))
VALIDO = re.compile(r"^[a-z0-9]+(?:[-_][a-z0-9]+)*$")
SEQUENCIA = re.compile(r"^[a-z]{0,3}\d+_\d{2,3}$")  # peça numerada em sequência: c61_01, slide12_003
DUPLICATA = re.compile(r"\s*\((\d+)\)$")
PRINT_MAC = re.compile(r"^(?:captura de tela|captura de pantalla|captura de ecrã|capture d.écran|screenshot|screen shot)[ _-]*(\d{4})-(\d{2})-(\d{2})(?:[ _-]*(?:às|a las|à|um|at)?[ _-]*(\d{1,2})[.:h](\d{2})[.:](\d{2}))?", re.I)
PRINT_EXT = re.compile(r"^captura-de-tela-(?:google chrome-)?(.*?)-(\d{2})-(\d{2})-(\d{4})-(\d{2})-(\d{2})-(\d+)$", re.I)


def slug(texto):
    t = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9_]+", "-", t)
    t = re.sub(r"-{2,}", "-", t).strip("-_")
    return t


def partes(nome):
    if nome.startswith(".") or "." not in nome[1:]:
        return nome, ""
    base, ext = nome.rsplit(".", 1)
    return base, ext


def e_excecao(nome, e_pasta=False):
    return (nome in EXCECOES or nome in IGNORAR or nome.startswith(".") or nome.startswith("_")
            or (e_pasta and re.match(r"^\d{2}-[a-z0-9-]+$", nome)))


def problemas(nome, e_pasta=False):
    if e_excecao(nome, e_pasta):
        return []
    base, ext = (nome, "") if e_pasta else partes(nome)
    p = []
    if " " in nome:
        p.append("espaço")
    if base != unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode():
        p.append("acento ou caractere especial")
    if base != base.lower() or ext != ext.lower():
        p.append("maiúscula")
    if not VALIDO.match(slug(base) or "x") or (not VALIDO.match(base) and not SEQUENCIA.match(base)):
        if "espaço" not in p and "acento ou caractere especial" not in p and "maiúscula" not in p:
            p.append("caractere fora de a-z 0-9 - _")
    if DUPLICATA.search(base):
        p.append("cópia do sistema '(n)'")
    palavras = set(slug(base).replace("_", "-").split("-"))
    ruins = [w for w in PROIBIDAS if w in palavras]
    if ruins:
        p.append("palavra vaga: " + ", ".join(ruins))
    if len(nome) > LIMITE:
        p.append(f"mais de {LIMITE} caracteres")
    if ext.lower() in EXT_TROCA:
        p.append(f"extensão .{ext} (use .{EXT_TROCA[ext.lower()]})")
    return p


def sugerir(nome, e_pasta=False):
    if e_excecao(nome, e_pasta):
        return nome
    base, ext = (nome, "") if e_pasta else partes(nome)
    m = PRINT_MAC.match(base)
    if m:
        a, me, d, h, mi, s = m.groups()
        resto = slug(base[m.end():])
        base = f"print-{a}-{me}-{d}" + (f"-{int(h):02d}{mi}{s}" if h else "") + (f"-{resto}" if resto else "")
    else:
        m = PRINT_EXT.match(base)
        if m:
            titulo, d, me, a, h, mi, n = m.groups()
            t = slug(titulo)
            t = t if len(t) <= 40 else t[:40].rsplit("-", 1)[0]
            base = f"print-{a}-{me}-{d}-{h}{mi}-{t}-{n}"
    dup = DUPLICATA.search(base)
    base = DUPLICATA.sub("", base)
    novo = slug(base)
    novo = "-".join(w for w in novo.split("-") if w not in PROIBIDAS) or novo
    if dup:
        novo += f"-{dup.group(1)}"
    ext = EXT_TROCA.get(ext.lower(), ext.lower())
    limite = LIMITE - (len(ext) + 1 if ext else 0)
    if len(novo) > limite:
        novo = novo[:limite].rstrip("-_")
    return f"{novo}.{ext}" if ext else novo


def percorrer(raiz, recursivo, pastas=False):
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = sorted(d for d in dirnames if d not in PODAR and not d.startswith("."))
        for f in sorted(filenames):
            if f not in IGNORAR and not f.startswith("."):
                yield dirpath, f, False
        if pastas:
            for d in dirnames:
                yield dirpath, d, True
        if not recursivo:
            break


def checar(raiz, recursivo, exemplos, saida_json, pastas=False):
    contagem, amostra, total, ruins = {}, {}, 0, 0
    for d, nome, e_pasta in percorrer(raiz, recursivo, pastas=pastas):
        total += 1
        p = problemas(nome, e_pasta)
        if p:
            ruins += 1
        for x in p:
            chave = x.split(":")[0]
            contagem[chave] = contagem.get(chave, 0) + 1
            amostra.setdefault(chave, [])
            if len(amostra[chave]) < exemplos:
                amostra[chave].append((os.path.relpath(os.path.join(d, nome), raiz), sugerir(nome, e_pasta)))
    if saida_json:
        print(json.dumps({"pasta": raiz, "total": total, "fora_do_padrao": ruins, "por_problema": contagem,
                          "exemplos": amostra}, ensure_ascii=False, indent=1))
    else:
        print(f"{raiz}\n{total} nomes conferidos, {ruins} fora do padrão ({(100 * ruins / total) if total else 0:.0f}%).")
        for k, v in sorted(contagem.items(), key=lambda x: -x[1]):
            print(f"  {v:6d}  {k}")
            for rel, sug in amostra[k]:
                print(f"            {rel}  →  {sug}")
    return 0 if ruins == 0 else 1


def protegido(raiz):
    """Sobe da pasta até a raiz do disco; recusa se achar uma pasta cujo nome está em PROTEGIDAS."""
    atual = os.path.abspath(raiz)
    while True:
        for marca in PROTEGIDAS:
            if os.path.isdir(os.path.join(atual, marca)) or os.path.basename(atual) == marca:
                return f"árvore com '{marca}' (guarda caminhos ou configuração que dependem dos nomes atuais)"
        pai = os.path.dirname(atual)
        if pai == atual:
            return None
        atual = pai


def renomear(raiz, recursivo, aplicar, forcar):
    motivo = protegido(raiz)
    if motivo and not forcar:
        sys.exit(f"recusado: {motivo}. Renomeie pela ferramenta dona do catálogo ou use --forcar "
                 "depois de atualizar as referências (catálogo, índice, skills, links).")
    plano, ocupados = [], {}
    itens = list(percorrer(raiz, recursivo, pastas=False))
    for d, nome, _ in itens:
        ocupados.setdefault(d, {x.lower() for x in os.listdir(d)})
    for d, nome, _ in itens:
        novo = sugerir(nome)
        if novo == nome:
            continue
        base, ext = partes(novo)
        n, candidato = 2, novo
        while candidato.lower() in ocupados[d] and candidato.lower() != nome.lower():
            candidato = f"{base}-{n}.{ext}" if ext else f"{base}-{n}"
            n += 1
        ocupados[d].add(candidato.lower())
        plano.append((os.path.join(d, nome), os.path.join(d, candidato)))
    for a, b in plano:
        print(f"{os.path.relpath(a, raiz)}  →  {os.path.basename(b)}")
    print(f"\n{len(plano)} arquivo(s) a renomear.")
    if not aplicar or not plano:
        print("simulação — nada alterado; repita com --aplicar" if plano else "nada a fazer")
        return 0
    manifesto = os.path.join(raiz, "_renomeacoes-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".json")
    feitos = []
    try:
        for a, b in plano:
            if os.path.exists(b) and os.path.basename(a).lower() != os.path.basename(b).lower():
                print(f"!! pulado (destino existe): {b}"); continue
            os.rename(a, b)
            feitos.append({"de": os.path.relpath(a, raiz), "para": os.path.relpath(b, raiz)})
    finally:
        json.dump({"raiz": os.path.abspath(raiz), "quando": datetime.datetime.now().isoformat(timespec="seconds"),
                   "renomeacoes": feitos}, open(manifesto, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(feitos)} renomeado(s). Desfazer: python3 {sys.argv[0]} desfazer '{manifesto}'")
    return 0


def desfazer(manifesto):
    m = json.load(open(manifesto, encoding="utf-8"))
    raiz = os.path.dirname(os.path.abspath(manifesto))
    for r in reversed(m["renomeacoes"]):
        a, b = os.path.join(raiz, r["para"]), os.path.join(raiz, r["de"])
        if os.path.exists(a) and not os.path.exists(b) or (os.path.exists(a) and a.lower() == b.lower()):
            os.rename(a, b)
        else:
            print(f"!! não desfeito: {r['para']}")
    print(f"{len(m['renomeacoes'])} revertido(s).")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    opc = lambda f: f in a
    val = lambda f, p: int(a[a.index(f) + 1]) if f in a else p
    if a[:1] == ["sugerir"] and len(a) >= 2:
        for nome in a[1:]:
            print(f"{nome}  →  {sugerir(nome)}   {problemas(nome) or 'ok'}")
        sys.exit(0)
    if a[:1] == ["checar"] and len(a) >= 2:
        sys.exit(checar(a[1], opc("--recursivo"), val("--exemplos", 3), opc("--json"), opc("--pastas")))
    if a[:1] == ["renomear"] and len(a) >= 2:
        sys.exit(renomear(a[1], opc("--recursivo"), opc("--aplicar"), opc("--forcar")))
    if a[:1] == ["desfazer"] and len(a) == 2:
        sys.exit(desfazer(a[1]))
    sys.exit(__doc__)
