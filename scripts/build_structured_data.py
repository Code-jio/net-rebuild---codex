from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


def read_json(name: str) -> object:
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


def write_json(name: str, data: object) -> None:
    (DATA_DIR / name).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def compact(value: object) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def key(value: str) -> str:
    return re.sub(r"\s+", "", value).strip()


def clean_name(value: str) -> str:
    return re.sub(r"\s+", "", value).strip()


def split_keywords(value: str) -> list[str]:
    value = value.replace("关键词：", "").replace("关键词:", "")
    parts = re.split(r"[|｜、,，/]+", value)
    return [part.strip() for part in parts if part.strip()]


def find_member_heading(paragraph: str, member_by_key: dict[str, dict]) -> dict | None:
    paragraph_key = key(paragraph)
    if paragraph_key in member_by_key:
        return member_by_key[paragraph_key]

    # Some section headings in the source document use a short name while the
    # contact table uses the full registered name.
    if not paragraph_key or len(paragraph_key) > 45:
        return None
    candidates = [
        member
        for member_key, member in member_by_key.items()
        if len(paragraph_key) >= 6
        and (paragraph_key in member_key or member_key in paragraph_key)
    ]
    return candidates[0] if len(candidates) == 1 else None


def fallback_summary(intro: list[str]) -> str:
    if not intro:
        return ""
    text = intro[0]
    parts = re.split(r"(?<=[。；;])", text)
    summary = "".join(parts[:2]).strip() or text[:180]
    return summary[:220].strip()


def parse_members() -> list[dict]:
    raw = read_json("members_docx_raw.json")
    table = raw["tables"][0]
    header = table[0]
    rows = table[1:]

    members = []
    for row in rows:
        record = {header[index]: compact(row[index]) if index < len(row) else "" for index in range(len(header))}
        name = clean_name(record.get("单位名称", ""))
        if not name:
            continue
        members.append(
            {
                "id": len(members) + 1,
                "name": name,
                "category": "",
                "location": "",
                "nature": "",
                "summary": "",
                "keywords": [],
                "intro": [],
                "sourceNote": record.get("备注", ""),
                "contactHidden": True,
                "privateContact": {
                    "name": record.get("联系人", ""),
                    "role": record.get("单位职务", ""),
                    "phone": record.get("手机", ""),
                },
                "media": {
                    "logo": "",
                    "image": "",
                    "aiImageStatus": "待补充",
                },
            }
        )

    member_by_key = {key(member["name"]): member for member in members}
    names = set(member_by_key.keys())
    paragraphs = raw["paragraphs"]

    start = 0
    for index, paragraph in enumerate(paragraphs):
        if paragraph == "第二部分 成员单位介绍":
            start = index + 1
            break

    current = None
    for paragraph in paragraphs[start:]:
        matched_member = find_member_heading(paragraph, member_by_key)
        if matched_member:
            current = matched_member
            if key(paragraph) == key(current["name"]):
                current["name"] = clean_name(paragraph)
            continue
        if not current:
            continue

        if paragraph.startswith("摘要：") or paragraph.startswith("摘要:"):
            current["summary"] = paragraph.split("：", 1)[-1] if "：" in paragraph else paragraph.split(":", 1)[-1]
        elif paragraph.startswith("关键词：") or paragraph.startswith("关键词:"):
            current["keywords"] = split_keywords(paragraph)
        elif paragraph.startswith("所在地：") or paragraph.startswith("所在地:"):
            current["location"] = paragraph.split("：", 1)[-1] if "：" in paragraph else paragraph.split(":", 1)[-1]
        elif paragraph.startswith("单位性质：") or paragraph.startswith("单位性质:"):
            current["nature"] = paragraph.split("：", 1)[-1] if "：" in paragraph else paragraph.split(":", 1)[-1]
            current["category"] = infer_category(current["nature"], current["name"])
        elif paragraph in {"单位介绍：", "单位简介：", "单位介绍:", "单位简介:"}:
            continue
        else:
            current["intro"].append(paragraph)

    for member in members:
        if not member["category"]:
            member["category"] = infer_category(member["nature"], member["name"])
        member["intro"] = [text for text in member["intro"] if text and not key(text) in names]
        if not member["summary"]:
            member["summary"] = fallback_summary(member["intro"])

    return members


def infer_category(nature: str, name: str) -> str:
    text = nature + name
    if "高校" in text or "大学" in text or "学院" in text or "院校" in text:
        return "高校"
    if "研究院" in text or "研究所" in text or "中心" in text:
        return "研究院"
    return "企业"


def parse_experts() -> list[dict]:
    raw = read_json("experts_raw.json")
    records = raw["sheets"][0]["records"] if raw["sheets"] else []
    experts = []
    for record in records:
        name = compact(record.get("姓名"))
        organization = compact(record.get("所在单位"))
        if not name and not organization:
            continue
        experts.append(
            {
                "id": int(record.get("序号") or len(experts) + 1),
                "name": name,
                "organization": organization,
                "gender": compact(record.get("性别")),
                "role": compact(record.get("工作单位及职务")),
                "expertise": compact(record.get("从事专业或研究方向、领域")),
                "notes": compact(record.get("备注")),
            }
        )
    return experts


def main() -> None:
    members = parse_members()
    experts = parse_experts()
    write_json("members.json", members)
    write_json("experts.json", experts)

    summary = {
        "members": len(members),
        "experts": len(experts),
        "memberCategories": sorted({member["category"] for member in members}),
        "sampleMember": members[0] if members else None,
        "sampleExpert": experts[0] if experts else None,
    }
    write_json("structured_summary.json", summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
