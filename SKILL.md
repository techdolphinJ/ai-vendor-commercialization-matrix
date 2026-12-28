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

The baseline source access date is **2026-11-30 (Asia/Taipei)**. The **2026-12-09 (Asia/Taipei)** follow-up adds evidence for `GLM-5.4`, `MiniMax-M4`, and `qwen4-35b-a3b` to their vendor cards and to both query modes. Fields awaiting verification in those additions use `pending_official_source`.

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
  MiniMax-M3.1-Flash at CNY 1.00 input / 4.00 output per 1M tokens on the MiniMax China API pay-as-you-go route. Cache reads cost CNY 0.10 per 1M tokens. MiniMax retired its hosted M2.7 model family on 2026-11-18.
  Source: https://platform.minimax.cn/docs/pricing/overview
  Source: https://platform.minimax.io/docs/faq/models.md

INTERNATIONAL AVAILABILITY AND COMPLIANCE
- Overseas availability — Yes
  MiniMax publishes a separate international API route and rate card. Its interim results report customer and developer use outside China.
  Source: https://platform.minimax.io/docs/pricing/overview
  Source: https://file.cdn.minimax.io/public/586c7995-cab1-41b5-9178-c06685b32c88.pdf
- Regional deployment — Officially undisclosed
  The China and international API routes are documented. A public model-level matrix of inference processing regions was not located.
  Source: https://platform.minimax.cn/docs/pricing/overview
  Source: https://platform.minimax.io/docs/pricing/overview
```
