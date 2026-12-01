"""Monta o relatório parcial e gera seu PDF a partir das fontes atuais.

Requer reportlab somente para a etapa de geração do PDF:
    python -m pip install reportlab
    python tools/gerar_relatorio.py
"""

from __future__ import annotations

import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def montar_markdown() -> str:
    modelo = (DOCS / "relatorio_base.md").read_text(encoding="utf-8")
    parte = (DOCS / "parte_thiago.md").read_text(encoding="utf-8")
    # A seção de Thiago é a seção 3 do relatório; evita dois títulos principais.
    parte = re.sub(r"(?m)^## ([1-9])\. ", r"### 3.\1. ", parte)
    parte = parte.replace("## Referência", "### 3.10. Referência", 1)
    parte = parte.replace("# Parte de Thiago — cifragem e decifragem RSA", "## 3. Cifragem e decifragem RSA — Thiago (concluída)", 1)
    for marcador, conteudo in {
        "{{PARTE_GUILHERME}}": (DOCS / "parte_guilherme.md").read_text(encoding="utf-8").rstrip(),
        "{{PARTE_THIAGO}}": parte,
        "{{CODIGO_RSA}}": "```python\n" + (ROOT / "rsa.py").read_text(encoding="utf-8").rstrip() + "\n```",
        "{{CODIGO_KEYGEN}}": "```python\n" + (ROOT / "keygen.py").read_text(encoding="utf-8").rstrip() + "\n```",
        "{{CODIGO_MAIN}}": "```python\n" + (ROOT / "main.py").read_text(encoding="utf-8").rstrip() + "\n```",
        "{{CODIGO_TESTES_INTEGRACAO}}": "```python\n" + (ROOT / "test_rsa.py").read_text(encoding="utf-8").rstrip() + "\n```",
        "{{CODIGO_DEMO}}": "```python\n" + (ROOT / "demo_thiago.py").read_text(encoding="utf-8").rstrip() + "\n```",
        "{{CODIGO_RSA_LIBRARY}}": "```python\n" + (ROOT / "rsa_library.py").read_text(encoding="utf-8").rstrip() + "\n```",
    }.items():
        modelo = modelo.replace(marcador, conteudo)
    if re.search(r"\{\{[A-Z_]+\}\}", modelo):
        raise ValueError("O relatório contém marcadores não preenchidos")
    destino = DOCS / "relatorio_missao4.md"
    destino.write_text(modelo.rstrip() + "\n", encoding="utf-8")
    return modelo


def registrar_fontes() -> None:
    fontes = Path("C:/Windows/Fonts")
    if fontes.exists():
        pdfmetrics.registerFont(TTFont("ArialUnicode", str(fontes / "arial.ttf")))
        pdfmetrics.registerFont(TTFont("ArialUnicodeBold", str(fontes / "arialbd.ttf")))
        pdfmetrics.registerFont(TTFont("ConsolasUnicode", str(fontes / "consola.ttf")))
        return
    for base in (Path("/usr/share/fonts/truetype/dejavu"), Path("/usr/share/fonts/dejavu")):
        if (base / "DejaVuSans.ttf").exists():
            pdfmetrics.registerFont(TTFont("ArialUnicode", str(base / "DejaVuSans.ttf")))
            pdfmetrics.registerFont(TTFont("ArialUnicodeBold", str(base / "DejaVuSans-Bold.ttf")))
            pdfmetrics.registerFont(TTFont("ConsolasUnicode", str(base / "DejaVuSansMono.ttf")))
            return
    raise RuntimeError("Fonte Arial ou DejaVu não encontrada para gerar o PDF")


def texto_inline(texto: str) -> str:
    texto = re.sub(r"\[([^]]+)\]\(([^)]+)\)", r"\1 (\2)", texto)
    texto = re.sub(r"\\text\{([^}]+)\}", r"\1", texto)
    texto = texto.replace("\\varphi", "φ").replace("\\cdot", "·").replace("$", "")
    texto = html.escape(texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", texto)
    texto = re.sub(r"\*(.+?)\*", r"<i>\1</i>", texto)
    texto = re.sub(r"`(.+?)`", r"<font name='ConsolasUnicode'>\1</font>", texto)
    return texto


def gerar_pdf(markdown: str) -> None:
    registrar_fontes()
    styles = {
        "h1": ParagraphStyle("h1", fontName="ArialUnicodeBold", fontSize=17, leading=21, textColor=colors.HexColor("#183153"), spaceBefore=13, spaceAfter=11, keepWithNext=True),
        "h2": ParagraphStyle("h2", fontName="ArialUnicodeBold", fontSize=12, leading=15, textColor=colors.HexColor("#183153"), spaceBefore=13, spaceAfter=7, keepWithNext=True),
        "h3": ParagraphStyle("h3", fontName="ArialUnicodeBold", fontSize=10, leading=13, textColor=colors.HexColor("#35506e"), spaceBefore=9, spaceAfter=5, keepWithNext=True),
        "body": ParagraphStyle("body", fontName="ArialUnicode", fontSize=9.5, leading=14, spaceAfter=8),
        "code": ParagraphStyle("code", fontName="ConsolasUnicode", fontSize=7.2, leading=10, leftIndent=8, rightIndent=5, spaceAfter=0, backColor=colors.HexColor("#f3f5f7")),
    }
    story = []
    paragrafo = []
    em_codigo = False

    def fechar_paragrafo() -> None:
        if paragrafo:
            story.append(Paragraph(texto_inline(" ".join(paragrafo)), styles["body"]))
            paragrafo.clear()

    for linha in markdown.splitlines():
        if linha.startswith("```"):
            fechar_paragrafo()
            em_codigo = not em_codigo
            story.append(Spacer(1, 5))
            continue
        if em_codigo:
            if not linha:
                story.append(Spacer(1, 7))
            else:
                codigo = html.escape(linha).replace(" ", "&nbsp;")
                story.append(Paragraph(codigo, styles["code"]))
            continue
        if linha.startswith("#"):
            fechar_paragrafo()
            nivel = len(linha) - len(linha.lstrip("#"))
            chave = "h1" if nivel == 1 else "h2" if nivel == 2 else "h3"
            story.append(Paragraph(texto_inline(linha[nivel:].strip()), styles[chave]))
        elif linha.startswith("|"):
            fechar_paragrafo()
            colunas = [coluna.strip() for coluna in linha.strip().strip("|").split("|")]
            if len(colunas) == 3 and not all(re.fullmatch(r":?-{3,}:?", coluna) for coluna in colunas):
                if colunas[0] != "Critério":
                    conteudo = (f"<b>{texto_inline(colunas[0])}</b><br/>"
                                f"Didático: {texto_inline(colunas[1])}<br/>"
                                f"Biblioteca: {texto_inline(colunas[2])}")
                    story.append(Paragraph(conteudo, styles["body"]))
        elif re.match(r"^(?:\d+\.|-)\s", linha):
            fechar_paragrafo()
            story.append(Paragraph(texto_inline(linha.strip()), styles["body"]))
        elif not linha.strip():
            fechar_paragrafo()
        else:
            paragrafo.append(linha.strip())
    fechar_paragrafo()

    destino = DOCS / "relatorio_missao4.pdf"
    largura, altura = A4
    documento = BaseDocTemplate(str(destino), pagesize=A4, leftMargin=45, rightMargin=45, topMargin=48, bottomMargin=45)
    frame = Frame(45, 45, largura - 90, altura - 93, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    def cabecalho_rodape(canvas, doc) -> None:
        canvas.saveState()
        canvas.setFont("ArialUnicode", 8)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(45, 26, "SecureDocs • Missão 4 • rascunho parcial")
        canvas.drawRightString(largura - 45, 26, f"Página {doc.page}")
        canvas.restoreState()

    documento.addPageTemplates(PageTemplate(id="relatorio", frames=[frame], onPage=cabecalho_rodape))
    documento.build(story)
    print(f"Gerados: {DOCS / 'relatorio_missao4.md'} e {destino}")


if __name__ == "__main__":
    gerar_pdf(montar_markdown())
