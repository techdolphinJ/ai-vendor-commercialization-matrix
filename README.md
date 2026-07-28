# AI Vendor Commercialization Matrix

**Decide which commercial setting an AI vendor can credibly support without opening a dozen documentation portals yourself.**

This repository is a source-bound comparison of AI-vendor commercialization readiness. It separates facts that are often compressed into a single, misleading score: published API pricing, international availability and compliance, developer openness, enterprise delivery evidence, model boundaries, and commercialization signals.

> **Sample release:** MiniMax, Zhipu GLM, and Google Gemini are fully documented. The remaining five vendors are deliberate placeholders until they receive the same source review.

## What is covered

| Vendor | Main matrix | Commercialization layer | Sample status |
| --- | --- | --- | --- |
| Volcano Engine | Not researched in this release | Not researched in this release | Placeholder |
| Alibaba Qwen | Not researched in this release | Not researched in this release | Placeholder |
| **MiniMax** | Complete | Complete | Sample |
| Moonshot AI (Kimi) | Not researched in this release | Not researched in this release | Placeholder |
| **Zhipu GLM** | Complete | Complete | Sample |
| OpenAI | Not researched in this release | Not researched in this release | Placeholder |
| Anthropic | Not researched in this release | Not researched in this release | Placeholder |
| **Google Gemini** | Complete | Complete | Sample |

Read the full matrix and its source register in [data/vendor-matrix.md](data/vendor-matrix.md).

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

## Why this matters

The useful comparison is not “which foundation model wins.” It is whether a vendor can be delivered into a real operating context with a price, a deployment boundary, an integration path, and evidence appropriate to procurement. **Application-layer delivery matters more than foundation-model positioning: the first half is call volume; the second half is delivery capability.**

## Scope of this release

This is an English, public-source portfolio artifact. It contains no customer data, credentials, or private-console observations. The repository intentionally does not make performance rankings, cost rankings, or investment recommendations.
