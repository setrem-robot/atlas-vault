"""Confere links internos, títulos e canvas do vault. Não altera nada.

Uso: python3 ferramentas/verificar_vault.py
Sai com 1 se achar algo quebrado. Links externos não são testados.
"""
from pathlib import Path
import json
import re
import sys
import unicodedata

VAULT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[\[([^\[\]]+)\]\]")


def nfc(texto):
    return unicodedata.normalize("NFC", texto)


def visivel(caminho):
    # O Obsidian ignora arquivo e pasta que começam com ponto.
    return not any(p.startswith(".") for p in caminho.relative_to(VAULT).parts)


def sem_codigo(texto):
    texto = re.sub(r"^```.*?^```", "", texto, flags=re.M | re.S)
    return re.sub(r"`[^`\n]*`", "", texto)


def normal(titulo):
    titulo = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", titulo)
    return " ".join(re.sub(r"[#|^:%\[\]\\*`]", " ", nfc(titulo)).split()).lower()


def titulos(nota):
    texto = re.sub(r"^```.*?^```", "", nota.read_text(encoding="utf-8"), flags=re.M | re.S)
    blocos = {"^" + b.lower() for b in re.findall(r"\^([\w-]+)\s*$", texto, flags=re.M)}
    return {normal(t) for t in re.findall(r"^#{1,6}\s+(.+)$", texto, flags=re.M)} | blocos


def main():
    arquivos = [p for p in VAULT.rglob("*") if p.is_file() and visivel(p)]
    por_caminho = {nfc(p.relative_to(VAULT).as_posix()).lower(): p for p in arquivos}
    por_nome = {nfc(p.name).lower(): p for p in arquivos}

    def achar(alvo):
        alvo = nfc(alvo).lower()
        for nome in (alvo, alvo + ".md"):
            if nome in por_caminho or nome in por_nome:
                return por_caminho.get(nome) or por_nome[nome]
        return None

    problemas = []

    def conferir(origem, link):
        alvo, _, titulo = link.split("|")[0].rstrip("\\").strip().partition("#")
        destino = achar(alvo) if alvo else origem
        nome = origem.relative_to(VAULT).as_posix()
        if destino is None:
            problemas.append(f"{nome}: arquivo não existe: {link}")
        elif titulo and destino.suffix == ".md":
            procurado = titulo.split("#")[-1]
            chave = procurado.lower() if procurado.startswith("^") else normal(procurado)
            if chave not in titulos(destino):
                problemas.append(f"{nome}: título não existe: {link}")

    notas = [p for p in arquivos if p.suffix == ".md"]
    canvas = [p for p in arquivos if p.suffix == ".canvas"]
    for nota in notas:
        for link in LINK.findall(sem_codigo(nota.read_text(encoding="utf-8"))):
            conferir(nota, link)
    for quadro in canvas:
        try:
            dados = json.loads(quadro.read_text(encoding="utf-8") or "{}")
        except json.JSONDecodeError as erro:
            problemas.append(f"{quadro.name}: JSON inválido: {erro}")
            continue
        ids = {n["id"] for n in dados.get("nodes", [])}
        for no in dados.get("nodes", []):
            if no.get("type") == "file":
                conferir(quadro, no["file"] + no.get("subpath", ""))
            for link in LINK.findall(sem_codigo(no.get("text", ""))):
                conferir(quadro, link)
        for seta in dados.get("edges", []):
            if not {seta["fromNode"], seta["toNode"]} <= ids:
                problemas.append(f"{quadro.name}: seta {seta['id']} aponta para bloco que não existe")

    print("\n".join(sorted(set(problemas))))
    print(f"{len(notas)} notas, {len(canvas)} canvas, {len(set(problemas))} problema(s).")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
