from __future__ import annotations

import json
import re
from io import BytesIO
from pathlib import Path

from docx import Document
from openpyxl import load_workbook
from PIL import Image
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
RESOURCE_DIR = ROOT / "resource"
DATA_DIR = ROOT / "data"
PUBLIC_RESOURCE_DIR = ROOT / "public" / "assets" / "resource"


def compact_text(value: object) -> str:
    if value is None:
        return ""
    text = str(value)
    return re.sub(r"\s+", " ", text).strip()


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def extract_experts(path: Path) -> dict:
    workbook = load_workbook(path, data_only=True)
    result = {"source": str(path), "sheets": []}

    for sheet in workbook.worksheets:
        rows = []
        for row in sheet.iter_rows(values_only=True):
            values = [compact_text(cell) for cell in row]
            if any(values):
                rows.append(values)

        header = rows[0] if rows else []
        records = []
        for values in rows[1:]:
            record = {}
            for index, value in enumerate(values):
                key = header[index] if index < len(header) and header[index] else f"字段{index + 1}"
                record[key] = value
            if any(record.values()):
                records.append(record)

        result["sheets"].append(
            {
                "name": sheet.title,
                "row_count": len(rows),
                "header": header,
                "records": records,
            }
        )

    return result


def extract_docx(path: Path) -> dict:
    document = Document(path)
    paragraphs = [compact_text(p.text) for p in document.paragraphs if compact_text(p.text)]

    tables = []
    for table in document.tables:
        table_rows = []
        for row in table.rows:
            values = [compact_text(cell.text) for cell in row.cells]
            if any(values):
                table_rows.append(values)
        if table_rows:
            tables.append(table_rows)

    return {
        "source": str(path),
        "paragraph_count": len(paragraphs),
        "table_count": len(tables),
        "paragraphs": paragraphs,
        "tables": tables,
    }


def extract_pdf(path: Path) -> dict:
    reader = PdfReader(str(path))
    pages = []
    for index, page in enumerate(reader.pages, start=1):
        text = compact_text(page.extract_text() or "")
        pages.append({"page": index, "text": text})

    return {
        "source": str(path),
        "page_count": len(reader.pages),
        "pages": pages,
    }


def extract_pdf_images(path: Path) -> list[dict]:
    PUBLIC_RESOURCE_DIR.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(path))
    assets = []

    for page_index, page in enumerate(reader.pages, start=1):
        for image_index, image in enumerate(getattr(page, "images", []), start=1):
            suffix = Path(image.name).suffix.lower() or ".bin"
            base_name = f"lab-page-{page_index}-image-{image_index}"
            output_path = PUBLIC_RESOURCE_DIR / f"{base_name}{suffix}"
            output_path.write_bytes(image.data)

            browser_path = output_path
            if suffix == ".jp2":
                try:
                    converted_path = PUBLIC_RESOURCE_DIR / f"{base_name}.png"
                    with Image.open(BytesIO(image.data)) as img:
                        img.save(converted_path)
                    browser_path = converted_path
                except Exception:
                    browser_path = output_path

            assets.append(
                {
                    "page": page_index,
                    "name": image.name,
                    "path": str(browser_path),
                    "publicPath": "/" + str(browser_path.relative_to(ROOT / "public")).replace("\\", "/"),
                    "bytes": len(image.data),
                }
            )

    write_json(DATA_DIR / "lab_intro_images.json", assets)
    return assets


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    inventory = []

    for path in sorted(RESOURCE_DIR.iterdir()):
        if not path.is_file():
            continue
        inventory.append({"name": path.name, "path": str(path), "bytes": path.stat().st_size})

        if path.suffix.lower() == ".xlsx":
            experts = extract_experts(path)
            write_json(DATA_DIR / "experts_raw.json", experts)
        elif path.suffix.lower() == ".docx":
            members = extract_docx(path)
            write_json(DATA_DIR / "members_docx_raw.json", members)
            (DATA_DIR / "members_docx_text.txt").write_text(
                "\n".join(members["paragraphs"]), encoding="utf-8"
            )
        elif path.suffix.lower() == ".pdf":
            lab = extract_pdf(path)
            write_json(DATA_DIR / "lab_intro_pdf_raw.json", lab)
            (DATA_DIR / "lab_intro_text.txt").write_text(
                "\n\n".join(f"Page {p['page']}\n{p['text']}" for p in lab["pages"]),
                encoding="utf-8",
            )
            extract_pdf_images(path)

    write_json(DATA_DIR / "resource_inventory.json", inventory)

    print(f"Extracted {len(inventory)} resource files into {DATA_DIR}")
    for item in inventory:
        print(f"- {item['name']} ({item['bytes']} bytes)")


if __name__ == "__main__":
    main()
