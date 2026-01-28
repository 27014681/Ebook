from pathlib import Path

PAGE_WIDTH = 595
PAGE_HEIGHT = 842
MARGIN_X = 50
MARGIN_Y = 60
LINE_GAP = 4

FONT_REGULAR = "F1"
FONT_BOLD = "F2"


def escape_pdf_text(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace("(", "\\(")
        .replace(")", "\\)")
    )


def wrap_text(text: str, font_size: int, max_width: int) -> list[str]:
    if not text:
        return [""]
    words = text.split()
    lines = []
    current = ""
    char_width = font_size * 0.55
    max_chars = max(int(max_width / char_width), 10)
    for word in words:
        if not current:
            current = word
            continue
        tentative = f"{current} {word}"
        if len(tentative) <= max_chars:
            current = tentative
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def parse_markdown(md_text: str) -> list[tuple[str, int, bool]]:
    lines = []
    for raw in md_text.splitlines():
        stripped = raw.strip()
        if stripped.startswith("# "):
            lines.append((stripped[2:].strip(), 20, True))
            lines.append(("", 12, False))
        elif stripped.startswith("## "):
            lines.append((stripped[3:].strip(), 16, True))
            lines.append(("", 12, False))
        elif stripped.startswith("### "):
            lines.append((stripped[4:].strip(), 14, True))
        elif stripped.startswith("- "):
            lines.append(("• " + stripped[2:].strip(), 11, False))
        elif stripped.startswith("> "):
            lines.append(("Note: " + stripped[2:].strip(), 11, False))
        elif stripped == "---":
            lines.append(("", 12, False))
        elif stripped.startswith("!["):
            lines.append(("[Visual inserted in PDF section]", 10, False))
        else:
            lines.append((stripped, 11, False))
    return lines


def build_text_pages(lines: list[tuple[str, int, bool]]) -> list[str]:
    pages = []
    current = []
    y = PAGE_HEIGHT - MARGIN_Y
    for text, size, bold in lines:
        wrapped = wrap_text(text, size, PAGE_WIDTH - 2 * MARGIN_X)
        for line in wrapped:
            needed = size + LINE_GAP
            if y - needed < MARGIN_Y:
                pages.append("\n".join(current))
                current = []
                y = PAGE_HEIGHT - MARGIN_Y
            font = FONT_BOLD if bold else FONT_REGULAR
            escaped = escape_pdf_text(line)
            current.append(f"BT /{font} {size} Tf 1 0 0 1 {MARGIN_X} {y} Tm ({escaped}) Tj ET")
            y -= needed
        if not text:
            y -= size * 0.4
    if current:
        pages.append("\n".join(current))
    return pages


def visual_page_ir35() -> str:
    commands = [
        "0.95 0.96 0.98 rg 50 500 495 120 re f",
        "0 0 0 rg",
        "BT /F2 20 Tf 1 0 0 1 70 600 Tm (IR35 Working Relationship Overview) Tj ET",
        "0.91 0.95 1 rg 70 430 200 100 re f",
        "0.98 0.93 0.85 rg 325 430 200 100 re f",
        "0 0 0 rg",
        "BT /F2 14 Tf 1 0 0 1 85 505 Tm (Outside IR35) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 485 Tm (Outcome-based delivery) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 468 Tm (Control over approach) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 451 Tm (Substitution credible) Tj ET",
        "BT /F2 14 Tf 1 0 0 1 340 505 Tm (Inside IR35) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 340 485 Tm (Role-based delivery) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 340 468 Tm (Client-led control) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 340 451 Tm (Limited substitution) Tj ET",
        "0.9 0.9 0.9 rg 70 320 455 70 re f",
        "0 0 0 rg",
        "BT /F2 12 Tf 1 0 0 1 85 360 Tm (Core indicators: Control, Substitution, Mutuality) Tj ET",
        "BT /F1 10 Tf 1 0 0 1 85 340 Tm (Use these to compare contract terms with day-to-day reality.) Tj ET",
    ]
    return "\n".join(commands)


def visual_page_comparison() -> str:
    commands = [
        "BT /F2 20 Tf 1 0 0 1 70 760 Tm (Inside vs Outside IR35) Tj ET",
        "0.91 0.95 1 rg 70 420 220 300 re f",
        "0.98 0.93 0.85 rg 305 420 220 300 re f",
        "0 0 0 rg",
        "BT /F2 14 Tf 1 0 0 1 85 690 Tm (Outside IR35) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 665 Tm (Outcome-focused delivery) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 647 Tm (Autonomy over methods) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 629 Tm (Substitution credible) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 611 Tm (Limited integration) Tj ET",
        "BT /F2 14 Tf 1 0 0 1 320 690 Tm (Inside IR35) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 320 665 Tm (Role-based delivery) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 320 647 Tm (Client-led control) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 320 629 Tm (Substitution limited) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 320 611 Tm (Higher integration) Tj ET",
    ]
    return "\n".join(commands)


def visual_page_plan() -> str:
    commands = [
        "BT /F2 20 Tf 1 0 0 1 70 760 Tm (30-Day IR35 Action Plan) Tj ET",
        "0.6 0.65 0.7 RG 70 680 455 0 re S",
        "0.2 0.4 1 rg 90 680 10 10 re f",
        "0.2 0.4 1 rg 210 680 10 10 re f",
        "0.2 0.4 1 rg 330 680 10 10 re f",
        "0.2 0.4 1 rg 450 680 10 10 re f",
        "0 0 0 rg",
        "BT /F1 11 Tf 1 0 0 1 80 655 Tm (Week 1: Baseline) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 200 655 Tm (Week 2: Align practices) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 310 655 Tm (Week 3: Evidence) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 430 655 Tm (Week 4: Review & plan) Tj ET",
        "0.95 0.96 0.98 rg 70 500 455 120 re f",
        "0 0 0 rg",
        "BT /F2 12 Tf 1 0 0 1 85 580 Tm (Key outputs by Day 30) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 560 Tm (Engagement summaries and evidence folder) Tj ET",
        "BT /F1 11 Tf 1 0 0 1 85 542 Tm (Aligned practices and review cadence) Tj ET",
    ]
    return "\n".join(commands)


def build_pdf(text_pages: list[str], output_path: Path) -> None:
    objects = []

    def add_object(content: str) -> int:
        objects.append(content)
        return len(objects)

    font_regular = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    font_bold = add_object("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")

    page_objects = []
    page_contents = []

    visual_pages = [visual_page_ir35(), visual_page_comparison(), visual_page_plan()]

    for content in visual_pages + text_pages:
        stream = f"<< /Length {len(content)} >>\nstream\n{content}\nendstream"
        content_obj = add_object(stream)
        page_contents.append(content_obj)

    for content_obj in page_contents:
        page = (
            "<< /Type /Page /Parent 0 0 R "
            f"/MediaBox [0 0 {PAGE_WIDTH} {PAGE_HEIGHT}] "
            f"/Resources << /Font << /{FONT_REGULAR} {font_regular} 0 R /{FONT_BOLD} {font_bold} 0 R >> >> "
            f"/Contents {content_obj} 0 R >>"
        )
        page_objects.append(add_object(page))

    kids = " ".join(f"{obj} 0 R" for obj in page_objects)
    pages_obj = add_object(f"<< /Type /Pages /Kids [{kids}] /Count {len(page_objects)} >>")

    # Update parent references
    for i, obj_num in enumerate(page_objects):
        objects[obj_num - 1] = objects[obj_num - 1].replace("/Parent 0 0 R", f"/Parent {pages_obj} 0 R")

    catalog_obj = add_object(f"<< /Type /Catalog /Pages {pages_obj} 0 R >>")

    xref_positions = []
    output = ["%PDF-1.4\n"]
    for i, obj in enumerate(objects, start=1):
        xref_positions.append(sum(len(part.encode("utf-8")) for part in output))
        output.append(f"{i} 0 obj\n{obj}\nendobj\n")

    xref_start = sum(len(part.encode("utf-8")) for part in output)
    output.append("xref\n")
    output.append(f"0 {len(objects) + 1}\n")
    output.append("0000000000 65535 f \n")
    for pos in xref_positions:
        output.append(f"{pos:010d} 00000 n \n")

    output.append("trailer\n")
    output.append(f"<< /Size {len(objects) + 1} /Root {catalog_obj} 0 R >>\n")
    output.append("startxref\n")
    output.append(f"{xref_start}\n")
    output.append("%%EOF\n")

    output_path.write_bytes("".join(output).encode("utf-8"))


def main() -> None:
    ebook_md = Path("/workspace/Ebook/ebook.md").read_text(encoding="utf-8")
    lines = parse_markdown(ebook_md)
    text_pages = build_text_pages(lines)
    output_path = Path("/workspace/Ebook/ebook.pdf")
    build_pdf(text_pages, output_path)


if __name__ == "__main__":
    main()
