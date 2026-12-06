#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert a .docx file into a self-contained, web-friendly HTML page.

The converter keeps the reading structure of the original document:
headings, paragraphs, run level formatting, hyperlinks, inline images,
page breaks and (merged) tables. Images are written next to the HTML in
an ``assets`` folder.
"""

from __future__ import annotations

import html
import os
import re
import shutil
import sys
from pathlib import Path

import docx
from docx.oxml.ns import qn

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
V = "urn:schemas-microsoft-com:vml"


def q(tag: str) -> str:
    return qn("w:" + tag)


FONT_STACKS = [
    (("宋体", "SimSun", "中易宋体"), '"SimSun","Songti SC","STSong",serif'),
    (("黑体", "SimHei", "中易黑体"), '"SimHei","Heiti SC","Microsoft YaHei",sans-serif'),
    (("微软雅黑", "Microsoft YaHei"), '"Microsoft YaHei","PingFang SC",sans-serif'),
    (("楷体", "KaiTi"), '"KaiTi","STKaiti","Kaiti SC",serif'),
    (("仿宋", "FangSong"), '"FangSong","STFangsong",serif'),
    (("方正小标宋",), '"FZXiaoBiaoSong-B05S","SimSun",serif'),
    (("等线", "DengXian"), '"DengXian","Microsoft YaHei",sans-serif'),
    (("华文楷体",), '"STKaiti","KaiTi",serif'),
    (("华文宋体",), '"STSong","SimSun",serif'),
]


def font_stack(name: str | None) -> str | None:
    if not name:
        return None
    for needles, stack in FONT_STACKS:
        if any(n in name for n in needles):
            return stack
    if re.search(r"[A-Za-z]", name):
        return f'"{name}",serif'
    return None


def twips_to_pt(value: str | None) -> float | None:
    try:
        return int(value) / 20.0
    except (TypeError, ValueError):
        return None


def twips_to_px(value: str | None) -> float | None:
    try:
        return int(value) / 15.0
    except (TypeError, ValueError):
        return None


class DocxConverter:
    def __init__(self, source: Path, out_dir: Path):
        self.source = source
        self.out_dir = out_dir
        self.doc = docx.Document(str(source))
        self.assets_dir = out_dir / "assets"
        self.image_cache: dict[str, str] = {}
        self.image_count = 0
        self.assets_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------ utils
    def save_image(self, rid: str) -> str | None:
        if rid in self.image_cache:
            return self.image_cache[rid]
        try:
            rel = self.doc.part.rels[rid]
            blob = rel.target_part.blob
            partname = str(rel.target_part.partname)
        except Exception:
            return None
        ext = os.path.splitext(partname)[1].lower()
        if ext not in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff"}:
            ext = ".png"
        self.image_count += 1
        name = f"image-{self.image_count:02d}{ext}"
        (self.assets_dir / name).write_bytes(blob)
        self.image_cache[rid] = f"assets/{name}"
        return self.image_cache[rid]

    def run_style(self, r) -> tuple[dict[str, str], str | None]:
        """Return (css declarations, font stack)."""
        rpr = r.find(qn("w:rPr"))
        css: dict[str, str] = {}
        font = None
        if rpr is None:
            return css, font

        rf = rpr.find(qn("w:rFonts"))
        if rf is not None:
            name = (
                rf.get(qn("w:eastAsia"))
                or rf.get(qn("w:ascii"))
                or rf.get(qn("w:hAnsi"))
            )
            font = font_stack(name)
            if font:
                css["font-family"] = font

        sz = rpr.find(qn("w:sz"))
        if sz is not None:
            try:
                css["font-size"] = f"{int(sz.get(qn('w:val'))) / 2:g}pt"
            except (TypeError, ValueError):
                pass

        color = rpr.find(qn("w:color"))
        if color is not None:
            val = color.get(qn("w:val"))
            if val and val not in {"auto", "000000"} and re.fullmatch(r"[0-9A-Fa-f]{6}", val):
                css["color"] = "#" + val

        if rpr.find(qn("w:b")) is not None:
            b = rpr.find(qn("w:b"))
            if b.get(qn("w:val")) not in {"0", "false"}:
                css["font-weight"] = "700"
        if rpr.find(qn("w:i")) is not None:
            i = rpr.find(qn("w:i"))
            if i.get(qn("w:val")) not in {"0", "false"}:
                css["font-style"] = "italic"
        if rpr.find(qn("w:u")) is not None:
            u = rpr.find(qn("w:u"))
            if u.get(qn("w:val")) not in {"none", "0", "false"}:
                css["text-decoration"] = "underline"

        shd = rpr.find(qn("w:shd"))
        if shd is not None:
            fill = shd.get(qn("w:fill"))
            if fill and fill != "auto":
                css["background-color"] = "#" + fill

        hl = rpr.find(qn("w:highlight"))
        if hl is not None:
            hl_color = {
                "yellow": "#fff3a3",
                "green": "#c6f6d5",
                "cyan": "#cffafe",
                "magenta": "#fbcfe8",
                "red": "#fecaca",
            }.get(hl.get(qn("w:val")), "#fff3a3")
            css["background-color"] = hl_color

        return css, font

    def render_image(self, element) -> str:
        """Render a w:drawing / w:pict element as an <img>."""
        blip = element.find(".//{%s}blip" % A)
        if blip is not None:
            rid = blip.get("{%s}embed" % R) or blip.get("{%s}link" % R)
        else:
            imgdata = element.find(".//{%s}imagedata" % V)
            rid = imgdata.get("{%s}id" % R) if imgdata is not None else None
        if not rid:
            return ""
        src = self.save_image(rid)
        if not src:
            return ""

        width = None
        extent = element.find(".//{%s}extent" % WP)
        if extent is not None:
            try:
                width = int(extent.get("cx")) / 9525.0
            except (TypeError, ValueError):
                width = None
        if width is None:
            shape = element.find(".//{%s}shape" % V)
            if shape is not None:
                m = re.search(r"width:([\d.]+)pt", shape.get("style", ""))
                if m:
                    width = float(m.group(1)) * 96 / 72

        style = f' style="width:{width:.0f}px"' if width else ""
        return f'<img class="doc-img" src="{src}"{style} alt="">'

    def render_run(self, r) -> str:
        css, _ = self.run_style(r)
        parts: list[str] = []
        for child in r.iterchildren():
            tag = child.tag
            if tag == qn("w:t"):
                parts.append(html.escape(child.text or "", quote=False))
            elif tag == qn("w:br"):
                if child.get(qn("w:type")) == "page":
                    parts.append('<span class="doc-page-break"></span>')
                else:
                    parts.append("<br>")
            elif tag == qn("w:tab"):
                parts.append('<span class="doc-tab"></span>')
            elif tag == qn("w:drawing") or tag == qn("w:pict"):
                parts.append(self.render_image(child))
            elif tag == qn("w:noBreakHyphen"):
                parts.append("-")
        inner = "".join(parts)
        if not inner:
            return ""
        style = ";".join(f"{k}:{v}" for k, v in css.items())
        vert = None
        rpr = r.find(qn("w:rPr"))
        if rpr is not None:
            va = rpr.find(qn("w:vertAlign"))
            if va is not None:
                vert = va.get(qn("w:val"))
        if vert == "superscript":
            inner = f"<sup>{inner}</sup>"
        elif vert == "subscript":
            inner = f"<sub>{inner}</sub>"
        if style:
            return f'<span style="{style}">{inner}</span>'
        return inner

    def render_paragraph(self, p) -> str:
        ppr = p.find(qn("w:pPr"))
        css: list[str] = []
        align = None
        is_heading = 0
        if ppr is not None:
            jc = ppr.find(qn("w:jc"))
            if jc is not None:
                align = jc.get(qn("w:val"))
            ind = ppr.find(qn("w:ind"))
            if ind is not None:
                first_chars = ind.get(qn("w:firstLineChars"))
                first = ind.get(qn("w:firstLine"))
                left = ind.get(qn("w:left"))
                if first_chars and int(first_chars) > 0:
                    css.append(f"text-indent:{int(first_chars) / 100:g}em")
                elif first and int(first) > 0:
                    css.append(f"text-indent:{twips_to_px(first):g}px")
                if left and int(left) > 0:
                    css.append(f"margin-left:{twips_to_px(left):g}px")
            spacing = ppr.find(qn("w:spacing"))
            if spacing is not None:
                before = twips_to_pt(spacing.get(qn("w:before")))
                after = twips_to_pt(spacing.get(qn("w:after")))
                line = spacing.get(qn("w:line"))
                rule = spacing.get(qn("w:lineRule"))
                if before is not None:
                    css.append(f"margin-top:{before:g}pt")
                if after is not None:
                    css.append(f"margin-bottom:{after:g}pt")
                if line and rule in (None, "auto") and int(line) > 240:
                    css.append(f"line-height:{int(line) / 240:.2f}")
            ps = ppr.find(qn("w:pStyle"))
            if ps is not None:
                style_id = (ps.get(qn("w:val")) or "").lower()
                m = re.search(r"(heading|标题)\s*([1-6])", style_id)
                if m:
                    is_heading = int(m.group(2))
                if style_id in {"title", "标题"}:
                    is_heading = 1
            outline = ppr.find(qn("w:outlineLvl"))
            if outline is not None and not is_heading:
                try:
                    is_heading = min(int(outline.get(qn("w:val"))) + 1, 6)
                except (TypeError, ValueError):
                    pass

        align_css = {
            "center": "text-align:center",
            "right": "text-align:right",
            "both": "text-align:justify",
            "distribute": "text-align:justify",
        }.get(align or "", "")

        parts: list[str] = []
        for child in p.iterchildren():
            if child.tag == qn("w:r"):
                parts.append(self.render_run(child))
            elif child.tag == qn("w:hyperlink"):
                rid = child.get(qn("r:id"))
                inner = "".join(
                    self.render_run(r) for r in child.iterchildren() if r.tag == qn("w:r")
                )
                href = ""
                if rid:
                    try:
                        href = self.doc.part.rels[rid].target_ref
                    except Exception:
                        href = ""
                if href and inner:
                    parts.append(
                        f'<a href="{html.escape(href)}" target="_blank" rel="noopener">{inner}</a>'
                    )
                else:
                    parts.append(inner)
            elif child.tag in (qn("w:ins"), qn("w:smartTag")):
                for r in child.iterchildren():
                    if r.tag == qn("w:r"):
                        parts.append(self.render_run(r))

        inner = "".join(parts)
        if not inner.strip():
            return ""

        tag = f"h{is_heading}" if is_heading else "p"
        style = ";".join(x for x in [align_css] + css if x)
        style_attr = f' style="{style}"' if style else ""
        cls = ' class="doc-heading"' if is_heading else ""
        return f"<{tag}{cls}{style_attr}>{inner}</{tag}>"

    def render_table(self, tbl) -> str:
        grid = tbl.find(qn("w:tblGrid"))
        widths: list[int] = []
        if grid is not None:
            for g in grid.findall(qn("w:gridCol")):
                try:
                    widths.append(int(g.get(qn("w:w")) or 0))
                except (TypeError, ValueError):
                    widths.append(0)

        rows = tbl.findall(qn("w:tr"))
        parsed: list[list[dict]] = []
        for tr in rows:
            col = 0
            cells = []
            for tc in tr.findall(qn("w:tc")):
                tcpr = tc.find(qn("w:tcPr"))
                span = 1
                vm = None
                if tcpr is not None:
                    gs = tcpr.find(qn("w:gridSpan"))
                    if gs is not None:
                        try:
                            span = max(1, int(gs.get(qn("w:val")) or 1))
                        except (TypeError, ValueError):
                            span = 1
                    v = tcpr.find(qn("w:vMerge"))
                    if v is not None:
                        vm = v.get(qn("w:val")) or "continue"
                cells.append({"tc": tc, "col": col, "span": span, "vm": vm})
                col += span
            parsed.append(cells)

        rowspans: dict[tuple[int, int], int] = {}
        for ri, cells in enumerate(parsed):
            for c in cells:
                if c["vm"] == "restart":
                    rs = 1
                    for rj in range(ri + 1, len(parsed)):
                        cont = next((x for x in parsed[rj] if x["col"] == c["col"]), None)
                        if cont is not None and cont["vm"] == "continue":
                            rs += 1
                        else:
                            break
                    rowspans[(ri, c["col"])] = rs

        wide = " doc-table--wide" if len(widths) >= 4 else ""
        out = [f'<div class="doc-table-scroll"><table class="doc-table{wide}">']
        if widths and sum(widths) > 0:
            total = sum(widths)
            out.append("<colgroup>")
            for w in widths:
                out.append(f'<col style="width:{w / total * 100:.2f}%">')
            out.append("</colgroup>")

        for ri, cells in enumerate(parsed):
            out.append("<tr>")
            for c in cells:
                if c["vm"] == "continue":
                    continue
                rs = rowspans.get((ri, c["col"]), 1)
                attrs = ""
                if c["span"] > 1:
                    attrs += f' colspan="{c["span"]}"'
                if rs > 1:
                    attrs += f' rowspan="{rs}"'
                tcpr = c["tc"].find(qn("w:tcPr"))
                style: list[str] = []
                if tcpr is not None:
                    shd = tcpr.find(qn("w:shd"))
                    if shd is not None:
                        fill = shd.get(qn("w:fill"))
                        if fill and fill != "auto":
                            style.append(f"background-color:#{fill}")
                    va = tcpr.find(qn("w:vAlign"))
                    if va is not None:
                        val = va.get(qn("w:val"))
                        if val == "center":
                            style.append("vertical-align:middle")
                        elif val == "bottom":
                            style.append("vertical-align:bottom")
                style_attr = f' style="{";".join(style)}"' if style else ""
                out.append(f"<td{attrs}{style_attr}>")
                out.append(self.render_blocks(c["tc"]))
                out.append("</td>")
            out.append("</tr>")
        out.append("</table></div>")
        return "".join(out)

    def render_blocks(self, container) -> str:
        out: list[str] = []
        for child in container.iterchildren():
            if child.tag == qn("w:p"):
                out.append(self.render_paragraph(child))
            elif child.tag == qn("w:tbl"):
                out.append(self.render_table(child))
            elif child.tag == qn("w:sdt"):
                content = child.find(qn("w:sdtContent"))
                if content is not None:
                    out.append(self.render_blocks(content))
        return "".join(out)

    def convert(self) -> dict:
        body = self.doc.element.body
        content = self.render_blocks(body)
        title = self.doc.core_properties.title or self.source.stem
        css = """
:root{--ink:#221f1a;--muted:#6d675b;--line:#d6cebc;--paper:#fffdf8;--wash:#f4eee2;--accent:#9a6a24}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"SimSun","Songti SC","STSong",serif;font-size:12pt;line-height:1.85;-webkit-font-smoothing:antialiased}
.doc{max-width:900px;margin:0 auto;padding:56px 64px 72px}
.doc p{margin:0 0 .6em;white-space:pre-wrap;text-align:justify;word-break:break-word}
.doc h1,.doc h2,.doc h3,.doc h4{font-family:"Microsoft YaHei","PingFang SC",sans-serif;line-height:1.45;color:#17140f;margin:1.5em 0 .7em;font-weight:700}
.doc h1{font-size:22pt;text-align:center;letter-spacing:.02em;margin-top:.4em}
.doc h2{font-size:15pt;border-left:4px solid var(--accent);padding-left:.55em}
.doc h3{font-size:13pt}
.doc a{color:#8a5a18;text-decoration:none;border-bottom:1px solid #d8b989}
.doc-img{max-width:100%;height:auto;display:block;margin:12px auto;border-radius:3px}
.doc-table-scroll{width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch}
.doc-table{width:100%;border-collapse:collapse;margin:14px 0 18px;table-layout:fixed;font-size:inherit}
.doc-table td{border:1px solid var(--line);padding:7px 9px;vertical-align:top;word-break:break-word}
.doc-table tr:first-child td{background:var(--wash)}
.doc-table p{margin:0 0 .25em;white-space:pre-wrap}
.doc-table p:last-child{margin-bottom:0}
.doc-page-break{display:block;height:1px;margin:26px 0;border-top:1px dashed #ded6c5}
.doc-table .doc-page-break{display:none}
.doc-tab{display:inline-block;width:2em}
sup,sub{font-size:.7em}
::selection{background:#f3dfae}
@media (max-width:720px){
  body{font-size:11.5pt}
  .doc{padding:28px 16px 48px}
  .doc-table{font-size:.92em}
  .doc-table td{padding:5px 6px}
  .doc-table--wide{min-width:720px}
}
@media print{
  body{background:#fff}
  .doc{max-width:none;padding:0}
}
"""
        page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<style>{css}</style>
</head>
<body>
<main class="doc">
{content}
</main>
</body>
</html>
"""
        (self.out_dir / "index.html").write_text(page, encoding="utf-8")
        return {
            "images": self.image_count,
            "paragraphs": len(self.doc.paragraphs),
            "tables": len(self.doc.tables),
        }


def convert(source: str | Path, out_dir: str | Path) -> dict:
    source = Path(source)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    return DocxConverter(source, out_dir).convert()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("usage: docx2html.py <source.docx> <out_dir>")
        raise SystemExit(1)
    info = convert(sys.argv[1], sys.argv[2])
    print(info)
