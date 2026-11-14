#!/usr/bin/env python3
"""Sync resume project links and portfolio project details from App.vue data."""

from __future__ import annotations

import re
import shutil
from io import BytesIO
from pathlib import Path

import fitz
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate

ROOT = Path(__file__).resolve().parents[1]
APP_VUE = ROOT / "src" / "App.vue"
RESUME = Path(
    "/Users/mac/Documents/ACHOMADU ONYINYE JOB HUNT FOLDER/achomadu-jason-resume.pdf"
)
BACKUP = RESUME.with_name("achomadu-jason-resume.backup.pdf")

PORTFOLIO_URL = "https://my-portfolio-topaz-zeta-22.vercel.app/#projects"

BRITHARVEST_LIVE = "https://britharvest.store/"
BRITHARVEST_CONTRACT = (
    "https://celo-sepolia.blockscout.com/address/"
    "0x69F31125289A1E6A84426473aA852c4E35ce12BE"
)

# On backup page 2 already — never duplicate in the appendix.
PAGE2_PROJECT_MARKERS = ("brit predictor", "britharvest")

ARMARI_DETAIL = {
    "role": "Creator & Lead Fullstack Developer",
    "subtitle": "AI Virtual Try-On · React Storefront",
    "bullets": [
        "Built a React + TypeScript fashion storefront with catalogue filters (category, price, colour, size), "
        "size selection, and booking for pickup or delivery with a payment-confirmation step.",
        "Shipped in-browser drag-and-zoom photo cropping so shoppers frame the garment area before try-on.",
        "Integrated IDM-VTON virtual try-on through a secure serverless call; typical turnaround ~20 seconds per look.",
        "Separated heavy inference from the client so model keys and GPU workloads never ship to the browser.",
    ],
}


def load_featured_from_app_vue() -> dict | None:
    text = APP_VUE.read_text(encoding="utf-8")
    block = re.search(r"const featuredProject = \{([\s\S]*?)\n\};", text)
    if not block:
        return None
    raw = block.group(1)
    name_m = re.search(r'name:\s*"([^"]+)"', raw)
    live_m = re.search(r'liveLink:\s*"([^"]+)"', raw)
    desc_m = re.search(r'description:\s*"((?:\\.|[^"])*)"', raw)
    contract_m = re.search(r'contractUrl:\s*"([^"]+)"', raw)
    if not (name_m and desc_m):
        return None
    return {
        "name": name_m.group(1),
        "description": desc_m.group(1).replace("\\n", " ").strip(),
        "liveLink": live_m.group(1) if live_m else None,
        "contractUrl": contract_m.group(1) if contract_m else None,
    }


def _parse_projects_block(raw: str) -> list[dict]:
    projects: list[dict] = []
    pattern = re.compile(
        r"name:\s*\"([^\"]+)\".*?description:\s*\"((?:\\.|[^\"])*)\".*?"
        r"githubLink:\s*(null|\"[^\"]*\").*?liveLink:\s*(null|\"[^\"]*\")"
        r"(?:.*?videoLink:\s*(null|\"[^\"]*\"))?",
        re.S,
    )
    for chunk in pattern.finditer(raw):
        name, desc, gh, live = chunk.group(1), chunk.group(2), chunk.group(3), chunk.group(4)
        video_raw = chunk.group(5) if chunk.lastindex and chunk.lastindex >= 5 else None
        desc = desc.replace("\\n", " ").strip()
        github = None if gh == "null" else gh.strip("\"")
        live_link = None if live == "null" else live.strip("\"")
        video = None
        if video_raw and video_raw != "null":
            video = video_raw.strip("\"")
        projects.append(
            {
                "name": name,
                "description": desc,
                "githubLink": github,
                "liveLink": live_link,
                "videoLink": video,
            }
        )
    return projects


def load_projects_from_source(text: str) -> list[dict]:
    block = re.search(r"const projects = \[(.*?)\n\];", text, re.S)
    if not block:
        raise RuntimeError("Could not find projects array in source")
    return _parse_projects_block(block.group(1))


def load_portfolio_projects_for_resume() -> list[dict]:
    """Same limited list as the portfolio site (not the old 15-project list)."""
    return load_projects_from_source(APP_VUE.read_text(encoding="utf-8"))


def link_line(project: dict) -> str:
    parts: list[str] = []
    if project.get("liveLink"):
        parts.append(f'<b>Live:</b> <link href="{project["liveLink"]}">{project["liveLink"]}</link>')
    if project.get("githubLink"):
        parts.append(
            f'<b>GitHub:</b> <link href="{project["githubLink"]}">{project["githubLink"]}</link>'
        )
    if project.get("videoLink"):
        parts.append(
            f'<b>Demo:</b> <link href="{project["videoLink"]}">{project["videoLink"]}</link>'
        )
    return " · ".join(parts) if parts else "<i>Links on request (see portfolio).</i>"


def featured_link_line(featured: dict) -> str:
    parts: list[str] = []
    if featured.get("liveLink"):
        parts.append(
            f'<b>Live:</b> <link href="{featured["liveLink"]}">{featured["liveLink"]}</link>'
        )
    if featured.get("contractUrl"):
        parts.append(
            f'<b>Contract:</b> <link href="{featured["contractUrl"]}">{featured["contractUrl"]}</link>'
        )
    return " · ".join(parts) if parts else ""


def appendix_projects_from_portfolio(projects: list[dict]) -> list[dict]:
    """Only extra resume projects not already on backup page 2 (e.g. Armari)."""
    chosen: list[dict] = []
    for p in projects:
        label = p["name"].lower()
        if any(marker in label for marker in PAGE2_PROJECT_MARKERS):
            continue
        chosen.append(p)
    return chosen


def build_portfolio_projects_page(projects: list[dict]) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=0.65 * inch,
        rightMargin=0.65 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
    )
    styles = getSampleStyleSheet()
    title = ParagraphStyle(
        "ResumeTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=13,
        spaceAfter=6,
        textColor=colors.black,
    )
    subtitle = ParagraphStyle(
        "ResumeSub",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        textColor=colors.HexColor("#333333"),
        spaceAfter=14,
    )
    name = ParagraphStyle(
        "ProjName",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        spaceBefore=10,
        spaceAfter=4,
        textColor=colors.black,
    )
    body = ParagraphStyle(
        "ProjBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=11,
        textColor=colors.HexColor("#222222"),
        spaceAfter=4,
        alignment=TA_LEFT,
    )
    links = ParagraphStyle(
        "ProjLinks",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        textColor=colors.HexColor("#1a4fad"),
        spaceAfter=2,
    )
    meta = ParagraphStyle(
        "ProjMeta",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=9,
        textColor=colors.HexColor("#444444"),
        spaceAfter=6,
    )
    bullet = ParagraphStyle(
        "ProjBullet",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=11,
        leftIndent=14,
        bulletIndent=0,
        spaceAfter=3,
        textColor=colors.HexColor("#222222"),
    )

    story = [
        Paragraph("ADDITIONAL RESUME PROJECT", title),
        Paragraph(
            "Page 2 lists Brit Predictor and BritHarvest (AI &amp; Blockchain). "
            "This page matches the limited projects on my portfolio. "
            f'<link href="{PORTFOLIO_URL}">{PORTFOLIO_URL}</link>',
            subtitle,
        ),
    ]

    for project in projects:
        story.append(Paragraph(project["name"], name))
        if "Armari" in project["name"]:
            story.append(
                Paragraph(
                    f'{ARMARI_DETAIL["role"]}<br/>{ARMARI_DETAIL["subtitle"]}',
                    meta,
                )
            )
            story.append(Paragraph(project["description"], body))
            for line in ARMARI_DETAIL["bullets"]:
                story.append(Paragraph(f"• {line}", bullet))
        else:
            story.append(Paragraph(project["description"], body))
        story.append(Paragraph(link_line(project), links))

    doc.build(story)
    return buffer.getvalue()


def redact_live_links(page: fitz.Page) -> None:
    for label in ("Live: https://britharvest.store/", "Live: https://britharvest.store"):
        for rect in page.search_for(label):
            page.add_redact_annot(
                fitz.Rect(rect.x0 - 2, rect.y0 - 4, rect.x1 + 4, rect.y1 + 4),
                fill=(1, 1, 1),
            )
    page.apply_redactions()


def insert_text_link(page: fitz.Page, x: float, y: float, label: str, url: str) -> None:
    page.insert_text((x, y), label, fontsize=9, fontname="helv", color=(0.1, 0.2, 0.7))
    width = fitz.get_text_length(label, fontname="helv", fontsize=9)
    page.insert_link(
        {"kind": fitz.LINK_URI, "from": fitz.Rect(x, y - 10, x + width, y + 2), "uri": url}
    )


def patch_resume_pages(doc: fitz.Document) -> None:
    page2 = doc[1]
    redact_live_links(page2)

    # BritHarvest project links (under role lines, before bullets)
    insert_text_link(page2, 36, 206, f"Live: {BRITHARVEST_LIVE}", BRITHARVEST_LIVE)
    contract_label = "Contract: celo-sepolia.blockscout.com/...ce12BE"
    insert_text_link(page2, 36, 218, contract_label, BRITHARVEST_CONTRACT)

def main() -> None:
    if not BACKUP.exists():
        raise SystemExit(f"Missing backup PDF: {BACKUP}")
    shutil.copy2(BACKUP, RESUME)

    all_projects = load_portfolio_projects_for_resume()
    appendix_projects = appendix_projects_from_portfolio(all_projects)
    if not appendix_projects:
        raise SystemExit("No appendix projects found.")
    appendix = build_portfolio_projects_page(appendix_projects)

    doc = fitz.open(RESUME)
    patch_resume_pages(doc)
    tmp = RESUME.with_suffix(".patched.pdf")
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()

    writer = PdfWriter()
    reader = PdfReader(tmp)
    for page in reader.pages:
        writer.add_page(page)

    appendix_reader = PdfReader(BytesIO(appendix))
    for page in appendix_reader.pages:
        writer.add_page(page)

    out_tmp = RESUME.with_suffix(".out.pdf")
    with out_tmp.open("wb") as f:
        writer.write(f)
    shutil.move(out_tmp, RESUME)
    tmp.unlink(missing_ok=True)

    names = ", ".join(p["name"] for p in appendix_projects)
    print(f"Updated {RESUME} ({len(writer.pages)} pages; appendix: {names})")


if __name__ == "__main__":
    main()
