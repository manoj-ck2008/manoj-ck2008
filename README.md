<!-- GitHub Profile README for https://github.com/manoj-ck2008 (publish as manoj-ck2008/manoj-ck2008) -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img alt="Manoj Chowdary Kari" src="./assets/header-dark.svg" width="100%" />
</picture>

<br />

CS undergrad at BMSCE, Bengaluru. I build deterministic enforcement boundaries for AI agents, offline verification tooling, full-stack web and mobile products, and scoped C++/Python fixes for upstream ML and observability infrastructure.

### Selected Systems

#### [agent-enforcement-boundary](https://github.com/manoj-ck2008/agent-enforcement-boundary) &nbsp;·&nbsp; `TypeScript` `Python` `Apache-2.0`
Zero-runtime-dependency data-plane authorization for AI agents and MCP tools. Enforces recursive-descent SQL AST narrowing with a 3-valued tautology prover, IPv4/IPv6 CIDR and DNS-rebinding SSRF guards, dot-path PII masking, pre-execution idempotency locks, and SHA-256 + Ed25519 receipt chains.
> `0 runtime deps` · `143 tests (39 suites)` · `72/72 L0-L7 attack conformance` · `0.429 ms full p99` · `npm run demo`

#### [shadowproof](https://github.com/manoj-ck2008/shadowproof) &nbsp;·&nbsp; `Python` `FastAPI` `React` `MCP` `MIT`
Offline-first forensic screening engine for OSINT, carbon MRV, and EPR evidence bundles, isolating probabilistic AI/OCR sensors from deterministic Python evaluators behind an `Observer` firewall. Runs 12 checks across 5 pillars (solar geometry, weighbridge and energy balance, 8-way D4 pHash + ORB RANSAC duplicate detection, geofence/timezone velocity, and C2PA provenance) and exports RFC 8785 (JCS) + Ed25519-signed `.spbundle.zip` archives.
> `12 offline checks` · `13/13 calibration benchmarks` · `OpenSSF Scorecard & CI passing` · `zero API keys required`

#### [MindsMeet](https://mindsmeet.vercel.app) &nbsp;·&nbsp; `React` `Three.js` `Express` `PostgreSQL` `pgvector` *(live app, private repo)*
Peer time-credit skill exchange deployed in production for BMSCE. Pairs a custom WebGL2/GLSL and Rapier3D interactive entrance with an Express API backed by PostgreSQL 16 (23-table Row-Level Security, append-only double-entry credit ledger, DB-enforced 11-state session machine) and 768-dim `pgvector` hybrid semantic search with Gemini tool calling.
> `live at mindsmeet.vercel.app` · `23/23 RLS tables` · `double-entry ledger` · `WebGL2 + Rapier3D` · `pgvector HNSW`

#### [WasegMul](https://github.com/manoj-ck2008/WasegMul) &nbsp;·&nbsp; `Kotlin` `Jetpack Compose` `KMP` `TFLite` `MIT`
On-device waste classification and live detection app combining dual fine-tuned EfficientNet-B0 models (4 categories, 30 subclasses), live CameraX YOLO11n/YOLOv8n detection, preallocated native `ByteBuffer` pipelines, Shannon-entropy arbitration across conflicting predictions, and Room v11 migrations over a shared Kotlin Multiplatform domain core.
> `100% on-device` · `36 test suites (262 tests)` · `zero network dependencies for core inference`

### Upstream Open Source

| Repository | PR | Scope |
| :--- | :--- | :--- |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#40688](https://github.com/openvinotoolkit/openvino/pull/40688) | C++ PyTorch FE `aten::_fft_c2r` translator, 64-bit signal sizes, FP16 promotion, and layer tests (fixes [#40650](https://github.com/openvinotoolkit/openvino/issues/40650)) |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#40640](https://github.com/openvinotoolkit/openvino/pull/40640) | Negative-axis support in `aten::take_along_dim` via `v12::ScatterElementsUpdate` |
| [open-telemetry/opentelemetry-python-contrib](https://github.com/open-telemetry/opentelemetry-python-contrib) | [#5424](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5424) | `aws-lambda` stable HTTP semantic conventions (`OTEL_SEMCONV_STABILITY_OPT_IN`) with query redaction |

Additional upstream contributions: [python/typeshed#17066](https://github.com/python/typeshed/pull/17066) (`colorful` `FloatInt` migration), [Kotlin/ktfmt#734](https://github.com/Kotlin/ktfmt/pull/734) (`.git-blame-ignore-revs` adoption docs), and edge-case review on [open-telemetry/opentelemetry-python#6003](https://github.com/open-telemetry/opentelemetry-python/pull/6003) (`Resource.__hash__` mutability).

### Stack & Technical Breadth

| Area | Stack |
| :--- | :--- |
| **Languages** | Python, TypeScript, C++, C, Java, Kotlin, SQL, Dart |
| **Frontend & Client** | React, Vite, Tailwind CSS, Three.js / WebGL2 / GLSL, Jetpack Compose (KMP), Flutter, JavaFX |
| **Backend & Data** | Node.js / Express, FastAPI, PostgreSQL (RLS, `pgvector`, ACID ledgers), MySQL, SQLite / Room, Raw JDBC |
| **ML & Security** | PyTorch, OpenVINO, OpenTelemetry, TFLite, YOLO, MCP, Ed25519, RFC 8785, C2PA, SQL AST parsers, SSRF guards |

---

<sub><strong>Contact:</strong> <a href="mailto:manojchowdary.kari@gmail.com">manojchowdary.kari@gmail.com</a> &nbsp;·&nbsp; Happy to talk systems engineering, full-stack tooling, applied AI, or open-source collaboration.</sub>
