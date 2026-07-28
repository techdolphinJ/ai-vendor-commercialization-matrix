# Vendor Matrix and Source Register

**Source access date:** 2026-07-28  
**Statuses:** `Yes` means a public official source is linked; `No` means the linked official source establishes the absence of an option; `Officially undisclosed` means no suitable public official source was located in this review. It is not a negative inference.

## Main matrix

| Vendor | Pricing anchor | International availability and compliance | Ecosystem openness | Enterprise maturity | Capability boundary |
| --- | --- | --- | --- | --- | --- |
| **Volcano Engine** | Doubao-Seed-Evolving: CNY 6 input / CNY 30 output per 1M tokens — [official Ark price page](https://www.volcengine.com/product/ark) | Overseas availability: **Officially undisclosed**; regional deployment: **Officially undisclosed**; data residency/compliance: **Yes (platform-level certifications; no Ark residency promise asserted)** — [Volcano Engine compliance](https://www.volcengine.com/trust/compliance) | **Yes** — [Ark API and SDK documentation](https://www.volcengine.com/docs/82379/1795150) | SLA: **Officially undisclosed**; private/local: **Officially undisclosed**; enterprise offering: **Yes** — [Ark model deployment documentation](https://www.volcengine.com/docs/82379/1795150) | Doubao Seed 2.0 documentation lists image, video, PDF/file input, tool calling, and generation capabilities; a stable public context-limit field was not located — [official Ark documentation](https://www.volcengine.com/docs/82379/1795150) |
| **Alibaba Qwen** | Qwen3.7-Max (0–1M-token request tier): CNY 12 input / CNY 36 output per 1M tokens — [official Model Studio pricing](https://help.aliyun.com/en/model-studio/model-pricing) | Overseas availability: **Yes**; regional deployment: **Yes** (US, Singapore, Japan, Germany, and China endpoints); data residency/compliance: **Officially undisclosed** — [Model Studio overview](https://help.aliyun.com/en/model-studio/what-is-model-studio) | **Yes** — [official Model Studio overview](https://help.aliyun.com/en/model-studio/what-is-model-studio) | SLA: **Officially undisclosed**; private/local: **Officially undisclosed**; enterprise offering: **Yes** (dedicated inference with resource isolation) — [official deployment documentation](https://help.aliyun.com/en/model-studio/model-deployment-introduction) | Qwen3.7-Plus: text, image, and video input; text output; 1M-token context; 64K max output — [official visual-understanding documentation](https://help.aliyun.com/en/model-studio/vision-model/) |
| **MiniMax** | M2.7: CNY 2.10 input / CNY 8.40 output per 1M tokens — [official pay-as-you-go price](https://platform.minimaxi.com/docs/guides/pricing-paygo) | Overseas availability: **Yes**; regional deployment: **Officially undisclosed**; data residency/compliance: **Officially undisclosed** — [HKEX annual results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0302/2026030202837.pdf) | **Yes** — [official MCP guide](https://platform.minimaxi.com/docs/guides/mcp-guide) | SLA: **Officially undisclosed**; private/local: **Yes**; enterprise offering: **Yes** — [local deployment guide](https://platform.minimaxi.com/docs/guides/local-deploy), [HKEX annual results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0302/2026030202837.pdf) | M2.7: text; 196K single-sequence limit in the official local-deployment guide — [source](https://platform.minimaxi.com/docs/guides/local-deploy) |
| **Moonshot AI (Kimi)** | Kimi K3: USD 3 cache-miss input / USD 15 output per 1M tokens (USD 0.30 cache-hit input) — [official K3 pricing](https://platform.kimi.ai/docs/pricing/chat-k3) | Overseas availability: **Officially undisclosed**; regional deployment: **Officially undisclosed**; data residency/compliance: **Officially undisclosed** | **Yes** — [official API overview](https://www.kimi.com/help/kimi-api/api-overview) | SLA: **Officially undisclosed**; private/local: **Yes** (open Kimi K2 weights); enterprise offering: **Yes** — [official deployment guidance](https://github.com/MoonshotAI/Kimi-K2/blob/main/docs/deploy_guidance.md), [Kimi for Business](https://www.kimi.com/zh-cn/business) | Kimi K3: 1,048,576-token context; tool calling, structured output, and web search documented — [official K3 pricing and specification](https://platform.kimi.ai/docs/pricing/chat-k3) |
| **Zhipu GLM** | GLM-4 Plus: CNY 5 per 1M tokens published; separate input/output figures: **Officially undisclosed** — [official model page](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) | Overseas availability: **Yes**; regional deployment: **Officially undisclosed**; data residency/compliance: **Officially undisclosed** — [HKEX annual report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101550_c.pdf) | **Yes** — [official model/API documentation](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) | SLA: **Officially undisclosed**; private/local: **Yes**; enterprise offering: **Yes** — [official API FAQ](https://docs.bigmodel.cn/cn/faq/api-issues), [HKEX annual report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101550_c.pdf) | GLM-4 Plus: text in/text out; 128K context; 4K max output — [official model page](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) |
| **OpenAI** | GPT-5.6 Sol: USD 5 input / USD 30 output per 1M tokens — [official model documentation](https://developers.openai.com/api/docs/models/gpt-5.6-sol) | Overseas availability: **Yes**; regional deployment: **Yes** (business data residency regions); data residency/compliance: **Yes** — [official data-residency announcement](https://openai.com/index/expanding-data-residency-access-to-business-customers-worldwide/) | **Yes** — [official MCP and connectors documentation](https://developers.openai.com/api/docs/guides/tools-connectors-mcp) | SLA: **Officially undisclosed**; private/local: **Officially undisclosed**; enterprise offering: **Yes** — [ChatGPT Enterprise documentation](https://help.openai.com/en/articles/8265053-what-is-chatgpt-enterprise) | GPT-5.6 Sol: 1.05M-token context; text and image input; text output; MCP supported — [official model documentation](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| **Anthropic** | Claude Sonnet 5: USD 2 input / USD 10 output per 1M tokens introductory pricing through 2026-08-31 (USD 3 / USD 15 standard thereafter) — [official pricing](https://claude.com/pricing) | Overseas availability: **Yes** (160+ countries); regional deployment: **Yes** (processing in US, Europe, Asia, and Australia); data residency/compliance: **Yes (US-only storage; US-only processing option by agreement)** — [official locations](https://www.anthropic.com/claude-ai-locations), [privacy center](https://privacy.anthropic.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers) | **Yes** — [official MCP connector documentation](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | SLA: **Officially undisclosed**; private/local: **Officially undisclosed**; enterprise offering: **Yes** — [Claude Enterprise pricing and features](https://claude.com/pricing) | Claude Sonnet 5: 1M-token context; 128K max output; adaptive thinking — [official model documentation](https://platform.claude.com/docs/en/about-claude/models/whats-new-sonnet-5) |
| **Google Gemini** | Gemini 3.1 Pro Preview (standard, <=200K prompt): USD 2 input / USD 12 output per 1M tokens — [official Gemini API price](https://ai.google.dev/gemini-api/docs/pricing) | Overseas availability: **Yes**; regional deployment: **Yes**; data residency/compliance: **Yes** — [available regions](https://ai.google.dev/gemini-api/docs/available-regions), [Vertex AI locations](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations), [Gemini Enterprise data residency](https://docs.cloud.google.com/gemini/enterprise/docs/locations) | **Yes** — [Gemini API documentation](https://ai.google.dev/gemini-api/docs) | SLA: **Yes**; private/local: **Officially undisclosed**; enterprise offering: **Yes** — [Vertex AI SLA](https://cloud.google.com/vertex-ai/sla), [Gemini Enterprise](https://cloud.google.com/gemini-enterprise) | Gemini 3.1 Pro Preview: multimodal; 1M-token context — [official model documentation](https://ai.google.dev/gemini-api/docs/models) |

## Commercialization signal layer

This layer is intentionally separate. It is an evidence register, not a revenue leaderboard. Values have their original scope and must not be compared across vendors.

| Vendor | Source grade | Public signal | Scope boundary | Source |
| --- | --- | --- | --- | --- |
| **Volcano Engine** | **Official announcement** | Volcano Engine cites IDC data that it held 46.4% of China public-cloud large-model call volume in 2024. | A company-hosted announcement citing an IDC market-share measure; China public-cloud call volume, not revenue. | [Official developer-community announcement](https://developer.volcengine.com/articles/7491601165575012406) |
| **Alibaba Qwen** | **Official announcement** | Alibaba reports annualized revenue from AI-related products of RMB 35.8B and 40% year-on-year Alibaba Cloud revenue growth in the cited period. | Alibaba Cloud / AI-related product portfolio metric; not Qwen-only revenue. | [Alibaba Group results announcement](https://www.alibabagroup.com/en-US/document-1991364841188622336) |
| **MiniMax** | **Financial filing** | FY2025 revenue: USD 79.0M; year-on-year growth: 158.9%. | Group-level revenue; includes AI-native products, Open Platform, and other AI-based enterprise services. | [HKEX audited annual results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0302/2026030202837.pdf) |
| **Moonshot AI (Kimi)** | **Officially undisclosed** | — | No financial filing or company announcement with a suitable public revenue, share, or growth figure was located in this review. | — |
| **Zhipu GLM** | **Financial filing** | FY2025 total revenue: CNY 724.3M; year-on-year growth: 131.9%. | Company-level figure; not a GLM API-only revenue measure. | [HKEX annual report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101550_c.pdf) |
| **OpenAI** | **Official announcement** | More than 1M paying business customers directly use OpenAI; ChatGPT Enterprise seats grew 9x year on year. | Company-wide business-platform adoption metric; not API revenue or a model-level figure. | [OpenAI business announcement](https://openai.com/index/1-million-businesses-putting-ai-to-work/) |
| **Anthropic** | **Officially undisclosed** | — | No financial filing or company announcement with a suitable public revenue, share, or growth figure was located in this review. | — |
| **Google Gemini** | **Official announcement** | Revenue from products built on Alphabet's generative-AI models grew more than 200% year on year in Q3 2025; Gemini Enterprise exceeded two million subscribers across 700 companies. | Portfolio-level generative-AI product metric and Gemini Enterprise adoption; not Gemini API-only revenue. | [Alphabet Q3 2025 earnings call](https://abc.xyz/investor/events/event-details/2025/2025-Q3-Earnings-Call-2025-4OI4Bac_Q9/default.aspx) |

## Evidence cards

### MiniMax

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | MiniMax-M2.7 lists CNY 2.10 input and CNY 8.40 output per 1M tokens. | [Official pricing](https://platform.minimaxi.com/docs/guides/pricing-paygo) |
| Overseas availability | Yes | The company reports serving users in more than 200 countries and regions, and enterprise customers and developers from more than 100 countries and regions. | [HKEX annual results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0302/2026030202837.pdf) |
| Regional deployment | Officially undisclosed | No public regional deployment matrix was located in the reviewed official materials. | — |
| Data residency / compliance | Officially undisclosed | No public model-service data-residency commitment or named compliance certification was located in the reviewed official materials. | — |
| Open ecosystem | Yes | Official MCP documentation describes a MiniMax MCP implementation and integration options. | [Official MCP guide](https://platform.minimaxi.com/docs/guides/mcp-guide) |
| Official SLA | Officially undisclosed | The public user agreement references service rules but no measurable public uptime commitment was located. | [User agreement](https://platform.minimaxi.com/zh/protocol/user-agreement) |
| Private / local deployment | Yes | The official guide documents local deployment of MiniMax-M2.7 through vLLM, SGLang, and MLX. | [Local deployment guide](https://platform.minimaxi.com/docs/guides/local-deploy) |
| Enterprise offering / case | Yes | The filing identifies an enterprise-facing Open Platform and reports enterprise customers and developers. A named customer case is not asserted here. | [HKEX annual results](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0302/2026030202837.pdf) |
| Capability boundary | Yes | The local-deployment guide sets a 196K single-sequence limit for M2.7; the selected price anchor is a text model. | [Local deployment guide](https://platform.minimaxi.com/docs/guides/local-deploy) |

### Zhipu GLM

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Partial official disclosure | GLM-4 Plus publishes CNY 5 per 1M tokens. The reviewed model page does not split this into separate input and output prices, so no pair is inferred. | [Official GLM-4 page](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) |
| Overseas availability | Yes | The HKEX annual report states that coding, agent, and enterprise large-model services cover 218 countries and regions. | [HKEX annual report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101550_c.pdf) |
| Regional deployment | Officially undisclosed | No public service-region deployment matrix was located in the reviewed official materials. | — |
| Data residency / compliance | Officially undisclosed | No public model-service data-residency commitment or named compliance certification was located in the reviewed official materials. | — |
| Open ecosystem | Yes | The official documentation provides model/API reference material, SDK examples, MCP capability, and tool-call documentation. | [Official GLM-4 page](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) |
| Official SLA | Officially undisclosed | No measurable public SLA was located in the reviewed official materials. | — |
| Private / local deployment | Yes | The official FAQ offers cloud private deployment and model fine-tuning services. | [Official API FAQ](https://docs.bigmodel.cn/cn/faq/api-issues) |
| Enterprise offering / case | Yes | The HKEX annual report describes enterprise-grade large-model services. No named customer case is asserted here. | [HKEX annual report](https://www.hkexnews.hk/listedco/listconews/sehk/2026/0331/2026033101550_c.pdf) |
| Capability boundary | Yes | GLM-4 Plus lists text input/output, a 128K context window, and a 4K maximum output. | [Official GLM-4 page](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) |

### Google Gemini

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | Gemini 3.1 Pro Preview standard paid tier lists USD 2 input and USD 12 output per 1M tokens for prompts up to 200K tokens. | [Official Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| Overseas availability | Yes | Google maintains a public Gemini API available-regions page. | [Available regions](https://ai.google.dev/gemini-api/docs/available-regions) |
| Regional deployment | Yes | Vertex AI publishes model availability by location, including global endpoints where applicable. | [Vertex AI locations](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations) |
| Data residency / compliance | Yes | Gemini Enterprise publishes data-residency commitments by location. | [Gemini Enterprise locations](https://docs.cloud.google.com/gemini/enterprise/docs/locations) |
| Open ecosystem | Yes | Google publishes Gemini API documentation and SDK/API guidance. | [Gemini API documentation](https://ai.google.dev/gemini-api/docs) |
| Official SLA | Yes | Vertex AI has a public service-level agreement with covered services and uptime objectives. | [Vertex AI SLA](https://cloud.google.com/vertex-ai/sla) |
| Private / local deployment | Officially undisclosed | No customer-operated private or self-hosted Gemini deployment was established by the reviewed official sources. | — |
| Enterprise offering / case | Yes | Gemini Enterprise is an official enterprise product with documented integrations and enterprise positioning. | [Gemini Enterprise](https://cloud.google.com/gemini-enterprise) |
| Capability boundary | Yes | Gemini 3.1 Pro documentation lists a multimodal model family and a 1M-token context window. | [Official model documentation](https://ai.google.dev/gemini-api/docs/models) |

### Volcano Engine

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | Doubao-Seed-Evolving lists CNY 6 input and CNY 30 output per 1M tokens. | [Official Ark pricing](https://www.volcengine.com/product/ark) |
| Overseas availability | Officially undisclosed | No Ark-specific overseas-availability statement was located in the reviewed public official materials. Generic cloud footprint is not substituted for ModelArk availability. | — |
| Regional deployment | Officially undisclosed | No public Ark service-region deployment matrix was located in the reviewed official materials. | — |
| Data residency / compliance | Yes (platform-level) | Volcano Engine publishes platform compliance certifications. This does not establish a ModelArk data-residency commitment and is not recorded as one. | [Volcano Engine compliance](https://www.volcengine.com/trust/compliance) |
| Open ecosystem | Yes | Ark publishes API, OpenAI-SDK-compatible, and multi-language SDK documentation. | [Official Ark documentation](https://www.volcengine.com/docs/82379/1795150) |
| Official SLA | Officially undisclosed | No measurable public Ark uptime or service-credit commitment was located in the reviewed official materials. | — |
| Private / local deployment | Officially undisclosed | Dedicated or isolated hosted capacity is not treated as customer-operated private or local deployment. No suitable public official source for the latter was located. | — |
| Enterprise offering / case | Yes | Official Ark documentation describes production model service capabilities and dedicated deployment options. No named customer case is asserted here. | [Official Ark documentation](https://www.volcengine.com/docs/82379/1795150) |
| Capability boundary | Yes | Official Ark documentation lists image, video, PDF/file input, tool calling, and generation capabilities. A stable model-specific context limit was not located, so none is inferred. | [Official Ark documentation](https://www.volcengine.com/docs/82379/1795150) |

### Alibaba Qwen

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | Qwen3.7-Max lists CNY 12 input and CNY 36 output per 1M tokens for the 0–1M-token request tier. | [Official Model Studio pricing](https://help.aliyun.com/en/model-studio/model-pricing) |
| Overseas availability | Yes | Model Studio publishes service endpoints outside mainland China, including US Virginia, Singapore, Japan Tokyo, and Germany Frankfurt. | [Model Studio overview](https://help.aliyun.com/en/model-studio/what-is-model-studio) |
| Regional deployment | Yes | The official overview publishes region-specific endpoints, rather than only country-level availability. | [Model Studio overview](https://help.aliyun.com/en/model-studio/what-is-model-studio) |
| Data residency / compliance | Officially undisclosed | The overview describes encrypted transmission and no training on customer data, but a product-specific data-residency commitment or named compliance certification was not located; neither is inferred. | [Model Studio overview](https://help.aliyun.com/en/model-studio/what-is-model-studio) |
| Open ecosystem | Yes | Model Studio documents APIs, SDKs, OpenAI-compatible interfaces, and MCP tool integrations. | [Official Model Studio overview](https://help.aliyun.com/en/model-studio/what-is-model-studio) |
| Official SLA | Officially undisclosed | No measurable public Model Studio SLA was located in the reviewed official materials. | — |
| Private / local deployment | Officially undisclosed | Official documentation establishes dedicated cloud inference with resource isolation, not customer-operated private or local deployment. | [Official deployment documentation](https://help.aliyun.com/en/model-studio/model-deployment-introduction) |
| Enterprise offering / case | Yes | Model Studio documents dedicated inference services for high-concurrency, low-latency workloads and resource isolation. No named customer case is asserted here. | [Official deployment documentation](https://help.aliyun.com/en/model-studio/model-deployment-introduction) |
| Capability boundary | Yes | Qwen3.7-Plus supports text, image, and video input; text output; a 1M-token context window; and 64K max output. | [Official visual-understanding documentation](https://help.aliyun.com/en/model-studio/vision-model/) |

### Moonshot AI (Kimi)

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | Kimi K3 lists USD 3 cache-miss input and USD 15 output per 1M tokens; cache-hit input is USD 0.30. | [Official K3 pricing](https://platform.kimi.ai/docs/pricing/chat-k3) |
| Overseas availability | Officially undisclosed | No suitable public official source was located in this review. Media reporting is intentionally not substituted. | — |
| Regional deployment | Officially undisclosed | No suitable public official source was located in this review. | — |
| Data residency / compliance | Officially undisclosed | No suitable public official source for data residency, data-export commitments, or named compliance certification was located in this review. | — |
| Open ecosystem | Yes | Kimi publishes OpenAI-compatible API documentation, SDK guidance, tool calling, and platform documentation. | [Official API overview](https://www.kimi.com/help/kimi-api/api-overview) |
| Official SLA | Officially undisclosed | No measurable public uptime or service-credit commitment was located in the reviewed official materials. | — |
| Private / local deployment | Yes (open-model scope) | Moonshot AI publishes deployment guidance for the open Kimi K2 weights. This does not assert private deployment for the hosted K3 service. | [Official Kimi K2 deployment guidance](https://github.com/MoonshotAI/Kimi-K2/blob/main/docs/deploy_guidance.md) |
| Enterprise offering / case | Yes | Kimi publishes a business offering. No named customer case is asserted here. | [Kimi for Business](https://www.kimi.com/zh-cn/business) |
| Capability boundary | Yes | Kimi K3 lists a 1,048,576-token context window, configurable reasoning, tool calls, structured output, and web search. | [Official K3 specification](https://platform.kimi.ai/docs/pricing/chat-k3) |

### OpenAI

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | GPT-5.6 Sol lists USD 5 input and USD 30 output per 1M tokens. | [Official model documentation](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |
| Overseas availability | Yes | OpenAI documents worldwide business use and supported access across global markets. | [Official data-residency announcement](https://openai.com/index/expanding-data-residency-access-to-business-customers-worldwide/) |
| Regional deployment | Yes | Eligible API and ChatGPT Enterprise/Edu customers can select data residency in specified regions. This is a data-location offering, not a claim that every model is deployed in every region. | [Official data-residency announcement](https://openai.com/index/expanding-data-residency-access-to-business-customers-worldwide/) |
| Data residency / compliance | Yes | OpenAI documents data-residency options for eligible API and ChatGPT Enterprise/Edu customers, plus default no-training treatment for business/API data unless customers opt in. | [Official data-residency announcement](https://openai.com/index/expanding-data-residency-access-to-business-customers-worldwide/) |
| Open ecosystem | Yes | OpenAI publishes API, SDK, and MCP/connectors documentation. | [Official MCP and connectors documentation](https://developers.openai.com/api/docs/guides/tools-connectors-mcp) |
| Official SLA | Officially undisclosed | No measurable public product SLA was located in the reviewed official materials. | — |
| Private / local deployment | Officially undisclosed | No customer-operated private or self-hosted OpenAI model deployment was established by the reviewed official sources. | — |
| Enterprise offering / case | Yes | ChatGPT Enterprise is a managed organization plan with privacy, security, central administration, SSO, SCIM, and usage insights. | [ChatGPT Enterprise documentation](https://help.openai.com/en/articles/8265053-what-is-chatgpt-enterprise) |
| Capability boundary | Yes | GPT-5.6 Sol lists a 1.05M-token context window, text and image input, text output, and MCP support. | [Official model documentation](https://developers.openai.com/api/docs/models/gpt-5.6-sol) |

### Anthropic

| Evidence label | Status | Recorded fact | Primary source |
| --- | --- | --- | --- |
| Representative price | Yes | Claude Sonnet 5 lists USD 2 input and USD 10 output per 1M tokens as introductory pricing through 2026-08-31; standard pricing is USD 3 / USD 15 thereafter. | [Official pricing](https://claude.com/pricing) |
| Overseas availability | Yes | Anthropic's official materials state that Claude is available in more than 160 countries. | [Anthropic Transparency Hub](https://www-cdn.anthropic.com/50384a465da97cce5cbd3abfa752f5b39d7b7f65.pdf) |
| Regional deployment | Yes | For commercial products, Anthropic says customer data may be processed in select countries in the US, Europe, Asia, and Australia. | [Anthropic Privacy Center](https://privacy.anthropic.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers) |
| Data residency / compliance | Yes (US-only scope) | Anthropic says data storage remains US-only and documents a US-only processing preference under specified arrangements. This is not presented as EU data residency. | [Anthropic Privacy Center](https://privacy.anthropic.com/en/articles/7996890-where-are-your-servers-located-do-you-host-your-models-on-eu-servers) |
| Open ecosystem | Yes | Anthropic documents remote MCP servers, MCP helpers in SDKs, and direct API integration. | [Official MCP connector documentation](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) |
| Official SLA | Officially undisclosed | No measurable public product SLA was located in the reviewed official materials. | — |
| Private / local deployment | Officially undisclosed | No customer-operated private or self-hosted Claude model deployment was established by the reviewed official sources. | — |
| Enterprise offering / case | Yes | Claude Enterprise documents role-based access, SCIM, audit logs, data-retention controls, IP allowlisting, and a HIPAA-ready offering. | [Claude Enterprise pricing and features](https://claude.com/pricing) |
| Capability boundary | Yes | Claude Sonnet 5 lists a 1M-token context window, 128K max output, adaptive thinking, and platform tooling. | [Official model documentation](https://platform.claude.com/docs/en/about-claude/models/whats-new-sonnet-5) |

## Update protocol

When another vendor is added, preserve the exact six-layer structure, keep unavailable facts as `Officially undisclosed`, and record the primary-source access date. Do not convert the commercialization layer into a score or a cross-company revenue table.
