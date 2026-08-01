# AI Vendor Commercialization Matrix

> **Related work — the AI go-global toolkit:** [AI Model Economics](https://github.com/techdolphinJ/ai-model-economics) (cost) → [AI Vendor Commercialization Matrix](https://github.com/techdolphinJ/ai-vendor-commercialization-matrix) (vendor selection) → [AI Go Global Compliance Map](https://github.com/techdolphinJ/ai-go-global-compliance-map) (compliance & landing).

**Decide which commercial setting an AI vendor can credibly support without opening a dozen documentation portals yourself.**

## Installation

```bash
npx skills add https://github.com/techdolphinJ/ai-vendor-commercialization-matrix --skill ai-vendor-commercialization-matrix
```

Works with Codex, Kimi Code, Gemini CLI, and other local coding agents. Send this repository's HTTPS URL to an agent and ask it to use the `ai-vendor-commercialization-matrix` skill.

> **Use the full HTTPS URL.** Do not use `techdolphinJ/ai-vendor-commercialization-matrix` shorthand; shorthand can trigger an SSH clone failure.

This repository is a source-bound comparison of AI-vendor commercialization readiness. It separates facts that are often compressed into a single, misleading score: published API pricing, international availability and compliance, developer openness, enterprise delivery evidence, model boundaries, and commercialization signals.

> **Current release:** all eight vendors are documented under the same source-bound structure. An `Officially undisclosed` label is a completed evidence outcome, not an unreviewed placeholder.

## What is covered

| Vendor | Main matrix | Commercialization layer | Sample status |
| --- | --- | --- | --- |
| Volcano Engine | Complete | Complete | Full record |
| Alibaba Qwen | Complete | Complete | Full record |
| MiniMax | Complete | Complete | Full record |
| Moonshot AI (Kimi) | Complete | Complete | Full record |
| Zhipu GLM | Complete | Complete | Full record |
| OpenAI | Complete | Complete | Full record |
| Anthropic | Complete | Complete | Full record |
| Google Gemini | Complete | Complete | Full record |

Read the full matrix and its source register in [data/vendor-matrix.md](data/vendor-matrix.md).

## Query it

Don't read the table — query it. Get any vendor's full, source-linked judgment in one command:

```bash
python3 query.py minimax
```

Use `python query.py minimax` instead if `python` is your Python 3 command.

## How to read one complete vendor judgment

**Google Gemini — a procurement-led, region-sensitive deployment.**

The record shows a public paid API price, documented global/region-aware service options, official data-residency documentation, a published Vertex AI SLA, and an enterprise product. It also records a meaningful boundary: the reviewed public material does **not** establish a customer-operated private or self-hosted Gemini deployment. That is a decision-relevant fact, not a missing score to be inferred away. The commercialization signal is separately tagged as an Alphabet official announcement and is explicitly a **generative-AI portfolio** metric, not Gemini-only revenue.

This is the intended use of every record: turn a commercial question into a set of traceable delivery constraints, rather than turning vendors into a ranking.

## Matrix design

The main matrix has five dimensions:

1. **Pricing anchor** — one representative model's current public input and output price per million tokens.
2. **International availability and compliance** — three independent labels: overseas availability, regional deployment, and data residency/compliance.
3. **Ecosystem openness** — public platform, API/SDK, or MCP documentation.
4. **Enterprise maturity** — three independent labels: published SLA, private/local deployment, and enterprise offering or public case evidence.
5. **Capability boundary** — hard model specifications such as context length and modalities.

The sixth dimension is intentionally outside the main matrix:

- **Commercialization signal layer** — evidence is labelled **Financial filing**, **Official announcement**, or **Authoritative media**. It is never normalized into a cross-company revenue comparison.

## Data contract

Every record follows these rules:

- Every populated claim links to its primary official source wherever one is publicly available.
- If a public official source cannot be located, the field says **Officially undisclosed** and no value is inferred from adjacent products, marketing copy, IP tests, or third-party lists.
- “Available in a country” and “processed in a service region” are separate claims. Neither is inferred from the other.
- Pricing is tied to an exact model and published unit. A vendor that publishes only a blended or non-I/O price is recorded as such; an input/output pair is not invented.
- Commercialization metrics retain their source grade and scope. Financial-filing figures, corporate announcements, and media reports are never treated as equivalent and are never used for cross-company revenue ranking.
- Source access date is recorded as **2026-07-28**. Live pricing, regions, and model lifecycles must be rechecked before an external commercial decision.

> Not investment advice. Verify current vendor terms and offerings before any decision.

## Why this matters

The useful comparison is not “which foundation model wins.” It is whether a vendor can be delivered into a real operating context with a price, a deployment boundary, an integration path, and evidence appropriate to procurement. **Application-layer delivery matters more than foundation-model positioning: the first half is call volume; the second half is delivery capability.**

## Scope of this release

This is an English, public-source portfolio artifact. It contains no customer data, credentials, or private-console observations. The repository intentionally does not make performance rankings, cost rankings, or investment recommendations.
