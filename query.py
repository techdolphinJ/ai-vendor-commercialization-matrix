#!/usr/bin/env python3
"""Read and display vendor judgments from data/vendor-matrix.md.

The Markdown matrix is the sole data source. This script deliberately keeps no
vendor facts, prices, or source URLs of its own.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent / "data" / "vendor-matrix.md"

# Aliases are interface vocabulary, not a second vendor dataset.
ALIASES = {
    "volcano": "Volcano Engine",
    "volcano engine": "Volcano Engine",
    "volcengine": "Volcano Engine",
    "火山": "Volcano Engine",
    "火山引擎": "Volcano Engine",
    "qwen": "Alibaba Qwen",
    "alibaba": "Alibaba Qwen",
    "alibaba qwen": "Alibaba Qwen",
    "tongyi": "Alibaba Qwen",
    "通义": "Alibaba Qwen",
    "通义千问": "Alibaba Qwen",
    "minimax": "MiniMax",
    "kimi": "Moonshot AI (Kimi)",
    "moonshot": "Moonshot AI (Kimi)",
    "moonshot ai": "Moonshot AI (Kimi)",
    "月之暗面": "Moonshot AI (Kimi)",
    "zhipu": "Zhipu GLM",
    "glm": "Zhipu GLM",
    "智谱": "Zhipu GLM",
    "智谱 glm": "Zhipu GLM",
    "openai": "OpenAI",
    "anthropic": "Anthropic",
    "gemini": "Google Gemini",
    "google gemini": "Google Gemini",
    "google": "Google Gemini",
}

PRIMARY_ORDER = [
    "Representative price",
    "Overseas availability",
    "Regional deployment",
    "Data residency / compliance",
    "Open ecosystem",
    "Official SLA",
    "Private / local deployment",
    "Enterprise offering / case",
    "Capability boundary",
]

SECTIONS = [
    ("PRICING ANCHOR", ["Representative price"]),
    (
        "INTERNATIONAL AVAILABILITY AND COMPLIANCE",
        [
            "Overseas availability",
            "Regional deployment",
            "Data residency / compliance",
        ],
    ),
    ("ECOSYSTEM OPENNESS", ["Open ecosystem"]),
    (
        "ENTERPRISE MATURITY",
        ["Official SLA", "Private / local deployment", "Enterprise offering / case"],
    ),
    ("CAPABILITY BOUNDARY", ["Capability boundary"]),
]

LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
MODEL_SERIES_PREFIX = "New model series since "


def parse_table(lines: list[str]) -> list[dict[str, str]]:
    """Parse the first pipe-delimited Markdown table in a sequence of lines."""
    start = next((i for i, line in enumerate(lines) if line.startswith("|")), None)
    if start is None or start + 1 >= len(lines):
        return []

    def cells(line: str) -> list[str]:
        return [cell.strip() for cell in line.strip().strip("|").split("|")]

    headers = cells(lines[start])
    rows: list[dict[str, str]] = []
    for line in lines[start + 2 :]:
        if not line.startswith("|"):
            break
        values = cells(line)
        if len(values) != len(headers):
            raise ValueError("A matrix table row does not match its header.")
        rows.append(dict(zip(headers, values)))
    return rows


def extract_evidence_cards(markdown: str) -> dict[str, dict[str, dict[str, str]]]:
    try:
        evidence = markdown.split("## Evidence cards", 1)[1]
    except IndexError as error:
        raise ValueError("Could not find the Evidence cards section.") from error

    cards: dict[str, dict[str, dict[str, str]]] = {}
    chunks = re.split(r"(?m)^### ", evidence)
    for chunk in chunks[1:]:
        vendor, _, body = chunk.partition("\n")
        table = parse_table(body.splitlines())
        if not table:
            continue
        cards[vendor.strip()] = {row["Evidence label"]: row for row in table}
    return cards


def extract_commercialization(markdown: str) -> dict[str, dict[str, str]]:
    try:
        section = markdown.split("## Commercialization signal layer", 1)[1]
        section = section.split("## Evidence cards", 1)[0]
    except IndexError as error:
        raise ValueError("Could not find the Commercialization signal layer.") from error
    rows = parse_table(section.splitlines())
    return {row["Vendor"].replace("**", ""): row for row in rows}


def clean_markdown(value: str) -> str:
    value = LINK_RE.sub(lambda match: match.group(1), value)
    return value.replace("**", "").replace("`", "").strip()


def source_urls(value: str) -> list[str]:
    urls: list[str] = []
    for url in re.findall(r"\((https?://[^)]+)\)", value):
        if url not in urls:
            urls.append(url)
    return urls


def print_source(value: str) -> None:
    urls = source_urls(value)
    if urls:
        for url in urls:
            print(f"  Source: {url}")
    else:
        print("  Source: —")


def print_evidence(row: dict[str, str]) -> None:
    print(f"- {row['Evidence label']} — {clean_markdown(row['Status'])}")
    print(f"  {clean_markdown(row['Recorded fact'])}")
    print_source(row["Primary source"])


def model_series_rows(card: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    return [row for label, row in card.items() if label.startswith(MODEL_SERIES_PREFIX)]


def load_data() -> tuple[dict[str, dict[str, dict[str, str]]], dict[str, dict[str, str]]]:
    try:
        markdown = DATA_FILE.read_text(encoding="utf-8")
    except FileNotFoundError as error:
        raise ValueError(f"Data source not found: {DATA_FILE}") from error
    cards = extract_evidence_cards(markdown)
    commercialization = extract_commercialization(markdown)

    for vendor, card in cards.items():
        missing = [label for label in PRIMARY_ORDER if label not in card]
        if missing:
            raise ValueError(f"{vendor} is missing evidence labels: {', '.join(missing)}")
        if vendor not in commercialization:
            raise ValueError(f"{vendor} is missing a commercialization record.")
    return cards, commercialization


def print_vendor(vendor: str, cards: dict[str, dict[str, dict[str, str]]], commercialization: dict[str, dict[str, str]]) -> None:
    card = cards[vendor]
    print("AI VENDOR COMMERCIALIZATION MATRIX")
    print(f"Vendor: {vendor}")
    print("Data source: data/vendor-matrix.md")

    for title, labels in SECTIONS:
        print(f"\n{title}")
        for label in labels:
            print_evidence(card[label])

    series = model_series_rows(card)
    if series:
        print("\nMODEL SERIES UPDATES")
        for row in series:
            print_evidence(row)

    commercial = commercialization[vendor]
    print(f"\nCOMMERCIALIZATION SIGNAL — {clean_markdown(commercial['Source grade'])}")
    print(clean_markdown(commercial["Public signal"]))
    print(f"Scope boundary: {clean_markdown(commercial['Scope boundary'])}")
    print_source(commercial["Source"])


def print_all(cards: dict[str, dict[str, dict[str, str]]], commercialization: dict[str, dict[str, str]]) -> None:
    print("AI VENDOR COMMERCIALIZATION MATRIX — ALL VENDORS")
    print("Data source: data/vendor-matrix.md")
    print()
    rows = []
    for vendor in cards:
        price = clean_markdown(cards[vendor]["Representative price"]["Recorded fact"])
        grade = clean_markdown(commercialization[vendor]["Source grade"])
        rows.append((vendor, price, grade))
    vendor_width = max(len("Vendor"), *(len(row[0]) for row in rows))
    print(f"{'Vendor':<{vendor_width}}  Pricing anchor / disclosure                   Commercialization source grade")
    print(f"{'-' * vendor_width}  {'-' * 52}  {'-' * 31}")
    for vendor, price, grade in rows:
        summary = price if len(price) <= 52 else price[:49] + "..."
        print(f"{vendor:<{vendor_width}}  {summary:<52}  {grade}")

    series_by_vendor = {vendor: model_series_rows(card) for vendor, card in cards.items()}
    if any(series_by_vendor.values()):
        print("\nMODEL SERIES UPDATES")
        for vendor, series in series_by_vendor.items():
            if series:
                print(f"\n{vendor}")
                for row in series:
                    print_evidence(row)

    print("\nRun `python3 query.py <vendor>` for a complete source-linked judgment.")


def print_usage(cards: dict[str, dict[str, dict[str, str]]]) -> None:
    aliases = "minimax, zhipu (or glm), kimi (or moonshot), volcano, qwen, openai, anthropic, gemini"
    print("Usage: python3 query.py <vendor>")
    print("       python3 query.py --all")
    print("       (use `python` instead when that is your Python 3 command)")
    print(f"Available vendors: {aliases}")
    print("Example: python3 query.py minimax")
    print(f"Matrix records: {', '.join(cards)}")


def main(argv: list[str]) -> int:
    try:
        cards, commercialization = load_data()
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if len(argv) != 2:
        print_usage(cards)
        return 0

    query = argv[1].strip().casefold()
    if query == "--all":
        print_all(cards, commercialization)
        return 0

    vendor = ALIASES.get(query)
    if vendor is None or vendor not in cards:
        print(f"Unknown vendor: {argv[1]}\n")
        print_usage(cards)
        return 2

    print_vendor(vendor, cards, commercialization)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
