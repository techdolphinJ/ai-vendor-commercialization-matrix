---
name: ai-vendor-commercialization-matrix
description: Query source-bound AI vendor commercialization readiness across pricing, international availability, ecosystem openness, enterprise maturity, capability boundaries, and separately scoped commercialization signals.
---

# AI Vendor Commercialization Matrix

Query a complete, source-linked commercial judgment for an AI vendor without manually reading the matrix table.

## Run

```bash
python3 query.py <vendor>
python3 query.py --all
```

If your environment exposes Python 3 as `python`, use `python query.py <vendor>` instead.

Supported vendor inputs: `minimax`, `zhipu` or `glm`, `kimi` or `moonshot`, `volcano`, `qwen`, `openai`, `anthropic`, and `gemini`. Inputs are case-insensitive; common Chinese aliases such as `火山` and `通义` are also accepted.

```bash
python3 query.py minimax
```

## Data source

`data/vendor-matrix.md` is the sole data source. `query.py` reads its existing evidence cards and separate commercialization layer at runtime; it contains no vendor prices, claims, or URLs of its own.

## Data contract

- Every populated record links to a public primary source where available.
- If no suitable public official source was found, the output says `Officially undisclosed`; do not infer, estimate, or use adjacent-product evidence to fill it.
- Country availability and service-region deployment remain separate facts.
- Commercialization signals retain their source grade and scope boundary. They are not a cross-company revenue ranking.

## Output example

`python3 query.py minimax` currently returns this source-linked fragment:

```text
AI VENDOR COMMERCIALIZATION MATRIX
Vendor: MiniMax
Data source: data/vendor-matrix.md

PRICING ANCHOR
- Representative price — Yes
  MiniMax-M2.7 lists CNY 2.10 input and CNY 8.40 output per 1M tokens.
  Source: https://platform.minimaxi.com/docs/guides/pricing-paygo

INTERNATIONAL AVAILABILITY AND COMPLIANCE
- Overseas availability — Yes
  The company reports serving users in more than 200 countries and regions, and enterprise customers and developers from more than 100 countries and regions.
  Source: https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0302/2026030202837.pdf
- Regional deployment — Officially undisclosed
  No public regional deployment matrix was located in the reviewed official materials.
  Source: —
```
