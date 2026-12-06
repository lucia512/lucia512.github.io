#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build every web preview asset used by the site.

Outputs
-------
public/previews/<teacher>/ppt/slide-XX.webp   full slide (1600x900)
public/previews/<teacher>/ppt/thumb-XX.webp   thumbnail (400x225)
public/previews/<teacher>/ppt/cover.webp      16:9 cover
public/previews/<teacher>/docs/<doc>/...      HTML edition of a .docx
public/previews/<teacher>/qr/...              QR images
public/apps/...                               interactive HTML apps (copied)
src/data/generated.json                       asset manifest consumed by Vue
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
PREVIEWS = PUBLIC / "previews"
DATA_FILE = ROOT / "src" / "data" / "generated.json"
sys.path.insert(0, str(ROOT / "scripts"))

import docx2html  # noqa: E402

PPTX = [
    {
        "teacher": "yang",
        "src": ROOT / "慧眼识AI，理性辨真假" / "杨来颜-《慧眼辫真假 理性用AI》教学课件.pptx",
        "cover": 3,
    },
    {
        "teacher": "liu",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "刘芳-《摘掉AI的“有色眼镜”》教学课件.pptx",
        "cover": 1,
    },
]

DOCX = [
    {
        "teacher": "yang",
        "slug": "design",
        "src": ROOT / "慧眼识AI，理性辨真假" / "杨来颜-《慧眼辫真假 理性用AI》教学设计.docx",
    },
    {
        "teacher": "yang",
        "slug": "task",
        "src": ROOT / "慧眼识AI，理性辨真假" / "杨来颜-《慧眼辫真假 理性用AI》学习任务单.docx",
    },
    {
        "teacher": "yang",
        "slug": "reflection",
        "src": ROOT / "慧眼识AI，理性辨真假" / "杨来颜-《慧眼辫真假 理性用AI》教学反思.docx",
    },
    {
        "teacher": "yang",
        "slug": "discussion",
        "src": ROOT / "慧眼识AI，理性辨真假" / "杨来颜-《慧眼辫真假 理性用AI》研讨记录表.docx",
    },
    {
        "teacher": "yang",
        "slug": "homework",
        "src": ROOT / "慧眼识AI，理性辨真假" / "杨来颜-《慧眼辫真假 理性用AI》作业练习.docx",
    },
    {
        "teacher": "liu",
        "slug": "design",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "刘芳-《摘掉AI的“有色眼镜”》教学设计.docx",
    },
    {
        "teacher": "liu",
        "slug": "worksheet",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "刘芳-《摘掉AI的“有色眼镜”》学习单.docx",
    },
    {
        "teacher": "liu",
        "slug": "reflection",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "刘芳-《摘掉AI的“有色眼镜“》教学反思.docx",
    },
    {
        "teacher": "liu",
        "slug": "discussion",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "刘芳-《摘掉AI的“有色眼镜“”》研讨记录表.docx",
    },
    {
        "teacher": "liu",
        "slug": "case",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "刘芳-《摘掉AI的“有色眼镜”》教学案例.docx",
    },
]

REPORTS = [
    {
        "slug": "survey",
        "src": ROOT / "调研报告" / "初中调查问卷分析报告（含图表）.docx",
    },
    {
        "slug": "literature",
        "src": ROOT / "调研报告" / "生成式AI伦理素养培育研究（文献综述）.docx",
    },
]

APPS = [
    {
        "teacher": "yang",
        "slug": "health",
        "src": ROOT / "慧眼识AI，理性辨真假" / "课程学习资源" / "AI体检小助手.html",
        "out": "ai-health.html",
    },
    {
        "teacher": "yang",
        "slug": "lab",
        "src": ROOT / "慧眼识AI，理性辨真假" / "课程学习资源" / "AI真相验证实验室.html",
        "out": "ai-truth-lab.html",
    },
    {
        "teacher": "liu",
        "slug": "eval-teacher",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "摘掉AI的“有色眼镜”课程资源包" / "《AI算法偏见课堂评价表》教师看板.html",
        "out": "liu-eval-teacher.html",
    },
    {
        "teacher": "liu",
        "slug": "eval-student",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "摘掉AI的“有色眼镜”课程资源包" / "《AI算法偏见课堂评价表》学生答题页面.html",
        "out": "liu-eval-student.html",
    },
    {
        "teacher": "liu",
        "slug": "scoreboard",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "摘掉AI的“有色眼镜”课程资源包" / "《小组积分表》.html",
        "out": "liu-scoreboard.html",
    },
]

QR = [
    {
        "teacher": "yang",
        "slug": "trial-1",
        "src": ROOT / "慧眼识AI，理性辨真假" / "研究课美篇二维码" / "《慧眼辨真假 理性用 AI》（第一轮试教.png",
    },
    {
        "teacher": "yang",
        "slug": "trial-2",
        "src": ROOT / "慧眼识AI，理性辨真假" / "研究课美篇二维码" / "《慧眼辨真假 理性用 AI》（第二轮试教）.png",
    },
    {
        "teacher": "liu",
        "slug": "trial-1",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "摘掉AI的“有色眼镜”美篇二维码" / "摘掉AI的“有色眼镜”第一轮试教.JPG",
    },
    {
        "teacher": "liu",
        "slug": "trial-2",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "摘掉AI的“有色眼镜”美篇二维码" / "摘掉AI的“有色眼镜”第二轮试教.JPG",
    },
    {
        "teacher": "liu",
        "slug": "promotion",
        "src": ROOT / "摘掉AI的“有色眼镜”" / "摘掉AI的“有色眼镜”美篇二维码" / "摘掉AI的“有色眼镜”推广课.JPG",
    },
]


def export_ppt(item: dict, reuse: Path | None = None) -> dict:
    teacher = item["teacher"]
    dest = PREVIEWS / teacher / "ppt"
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    raw = Path(reuse) if reuse else dest / "_raw"
    if reuse is None:
        raw.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(ROOT / "scripts" / "export_pptx.ps1"),
                "-Source",
                str(item["src"]),
                "-Out",
                str(raw),
            ],
            check=True,
            capture_output=True,
        )

    files = sorted(
        raw.glob("*.PNG"),
        key=lambda p: int(re.search(r"(\d+)", p.stem).group(1)),
    )
    if not files:
        raise RuntimeError(f"no slides exported for {teacher}")

    slides = []
    thumbs = []
    for index, png in enumerate(files, 1):
        image = Image.open(png).convert("RGB")
        slide_name = f"slide-{index:02d}.webp"
        thumb_name = f"thumb-{index:02d}.webp"
        image.save(dest / slide_name, "WEBP", quality=84, method=6)
        thumb = image.copy()
        thumb.thumbnail((420, 420), Image.LANCZOS)
        thumb.save(dest / thumb_name, "WEBP", quality=76, method=6)
        slides.append(f"previews/{teacher}/ppt/{slide_name}")
        thumbs.append(f"previews/{teacher}/ppt/{thumb_name}")

    cover_image = Image.open(files[item["cover"] - 1]).convert("RGB")
    cover_image.thumbnail((1280, 1280), Image.LANCZOS)
    cover_image.save(dest / "cover.webp", "WEBP", quality=86, method=6)

    if reuse is None:
        shutil.rmtree(raw, ignore_errors=True)

    return {
        "count": len(files),
        "cover": f"previews/{teacher}/ppt/cover.webp",
        "slides": slides,
        "thumbs": thumbs,
        "sourceSize": item["src"].stat().st_size,
    }


def build_docx(item: dict) -> dict:
    teacher = item["teacher"]
    slug = item["slug"]
    out = PREVIEWS / teacher / "docs" / slug
    if out.exists():
        shutil.rmtree(out)
    info = docx2html.convert(item["src"], out)
    return {
        "preview": f"previews/{teacher}/docs/{slug}/index.html",
        "size": item["src"].stat().st_size,
        **info,
    }


def build_apps() -> dict:
    out_dir = PUBLIC / "apps"
    out_dir.mkdir(parents=True, exist_ok=True)
    result: dict[str, dict] = {}
    for item in APPS:
        dest = out_dir / item["out"]
        shutil.copyfile(item["src"], dest)
        teacher = item["teacher"]
        entry = result.setdefault(teacher, {"items": {}, "covers": {}})
        entry["items"][item["slug"]] = {
            "preview": f"apps/{item['out']}",
            "size": item["src"].stat().st_size,
        }
        # optional screenshot produced separately
        shot = out_dir / (item["slug"] + ".webp")
        if shot.exists():
            entry["covers"][item["slug"]] = f"apps/{shot.name}"
    return result


def build_qr() -> dict:
    result: dict[str, list] = {}
    for item in QR:
        dest_dir = PREVIEWS / item["teacher"] / "qr"
        dest_dir.mkdir(parents=True, exist_ok=True)
        ext = item["src"].suffix.lower()
        dest = dest_dir / f"{item['slug']}{ext}"
        shutil.copyfile(item["src"], dest)
        with Image.open(dest) as im:
            width, height = im.size
        result.setdefault(item["teacher"], []).append(
            {
                "slug": item["slug"],
                "src": f"previews/{item['teacher']}/qr/{dest.name}",
                "width": width,
                "height": height,
            }
        )
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-ppt", action="store_true", help="reuse slide images from generated.json")
    args = parser.parse_args()

    for folder in (PREVIEWS, PUBLIC / "apps"):
        folder.mkdir(parents=True, exist_ok=True)

    previous: dict[str, dict] = {}
    if DATA_FILE.exists():
        previous = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    manifest: dict[str, dict] = {
        "yang": {},
        "liu": {},
        "reports": {},
    }

    for item in PPTX:
        if args.skip_ppt:
            ppt = previous.get(item["teacher"], {}).get("ppt")
            if not ppt:
                raise SystemExit("no previous ppt data; run without --skip-ppt")
            manifest[item["teacher"]]["ppt"] = ppt
            continue
        print(f"[ppt] {item['teacher']} ...")
        manifest[item["teacher"]]["ppt"] = export_ppt(item)

    docs: dict[str, dict] = {}
    for item in DOCX:
        print(f"[docx] {item['teacher']}/{item['slug']} ...")
        docs.setdefault(item["teacher"], {})[item["slug"]] = build_docx(item)
    for teacher, value in docs.items():
        manifest[teacher]["docs"] = value

    report_docs: dict[str, dict] = {}
    for item in REPORTS:
        print(f"[report] {item['slug']} ...")
        report_docs[item["slug"]] = build_docx({"teacher": "reports", **item})
    manifest["reports"]["docs"] = report_docs

    apps = build_apps()
    for teacher, value in apps.items():
        manifest[teacher]["apps"] = value

    qr = build_qr()
    for teacher, value in qr.items():
        manifest[teacher]["qr"] = value

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"manifest -> {DATA_FILE}")
    print("done")


if __name__ == "__main__":
    main()
