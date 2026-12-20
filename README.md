<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img alt="Manoj Chowdary Kari" src="./assets/header-dark.svg" width="100%" />
</picture>

<br />

CS undergrad at BMSCE, Bengaluru. I build deterministic enforcement boundaries for AI agents, offline verification tooling, full-stack web and mobile products, and scoped C++/Python fixes for upstream ML and observability infrastructure.

<sub><strong>Currently:</strong> Contributing upstream to OpenVINO, OpenTelemetry, and Typeshed &nbsp;·&nbsp; Open to systems / AI-infra internships, LFX/GSoC 2027, and open-source collaboration.</sub>

### Selected Systems

#### [agent-enforcement-boundary](https://github.com/manoj-ck2008/agent-enforcement-boundary) &nbsp;·&nbsp; `TypeScript` `Python` `Apache-2.0`
Zero-runtime-dependency data-plane authorization for AI agents and MCP tools. Enforces SQL AST narrowing, CIDR/DNS-rebinding SSRF guards, dot-path PII masking, pre-execution idempotency, and SHA-256 + Ed25519 receipt chains.
> `0 runtime deps` · `143 tests (39 suites)` · [`72/72 L0-L7 conformance`](https://github.com/manoj-ck2008/agent-enforcement-boundary/blob/main/conformance/run.ts) · [`0.429 ms full p99`](https://github.com/manoj-ck2008/agent-enforcement-boundary/blob/main/benchmark/run.ts) · [`CI passing`](https://github.com/manoj-ck2008/agent-enforcement-boundary/actions/workflows/ci.yml) · [`architecture`](https://github.com/manoj-ck2008/agent-enforcement-boundary/blob/main/ARCHITECTURE.md)

#### [shadowproof](https://github.com/manoj-ck2008/shadowproof) &nbsp;·&nbsp; `Python` `FastAPI` `React` `MCP` `MIT`
Offline-first forensic screening engine for OSINT, carbon MRV, and EPR evidence bundles. Runs 12 deterministic checks across 5 physical and provenance pillars and exports RFC 8785 (JCS) + Ed25519-signed `.spbundle.zip` archives.
> [`v2.0.0`](https://github.com/manoj-ck2008/shadowproof/releases/tag/v2.0.0) · `12 offline checks` · [`13/13 calibration benchmarks`](https://github.com/manoj-ck2008/shadowproof/blob/main/docs/BENCHMARKS.md) · [`OpenSSF Scorecard`](https://scorecard.dev/viewer/?uri=github.com/manoj-ck2008/shadowproof) · `zero API keys`

#### [MindsMeet](https://mindsmeet.vercel.app) &nbsp;·&nbsp; `React` `Three.js` `Express` `PostgreSQL` `pgvector` *(live app, private repo)*
Peer time-credit skill exchange deployed in production for BMSCE. Combines a WebGL2/GLSL and Rapier3D interactive entrance with PostgreSQL 16 (23-table RLS, append-only double-entry ledger, 11-state session machine) and `pgvector` semantic search.
> [`live at mindsmeet.vercel.app`](https://mindsmeet.vercel.app) · `23/23 RLS tables` · `double-entry ledger` · `pgvector HNSW`

#### [WasegMul](https://github.com/manoj-ck2008/WasegMul) &nbsp;·&nbsp; `Kotlin` `Jetpack Compose` `KMP` `TFLite` `MIT`
On-device waste classification and live detection app pairing dual EfficientNet models (4 categories, 30 subclasses) with CameraX YOLO detection, Shannon-entropy arbitration, and Room v11 over a Kotlin Multiplatform core.
> `100% on-device` · `36 test suites (262 tests)` · `zero-alloc ByteBuffer pipeline` · [`architecture`](https://github.com/manoj-ck2008/WasegMul/blob/main/docs/architecture.md)

<sub><strong>Also public:</strong> <a href="https://github.com/manoj-ck2008/placementEval"><strong>placementEval</strong></a> (Java 21, JavaFX 21, PostgreSQL / H2 raw JDBC, MIT) &nbsp;·&nbsp; Standalone placement readiness suite with 78 JUnit 5 tests across 22 suites, diagnostic roadmaps, and cutoff matching (<a href="https://github.com/manoj-ck2008/placementEval/blob/main/docs/ARCHITECTURE_DIAGRAMS.md">architecture</a>).</sub>

### Upstream Open Source

<!-- PR_STATUS_TABLE:START -->
| Repository | PR | Status | Scope |
| :--- | :--- | :--- | :--- |
| [python/typeshed](https://github.com/python/typeshed) | [#17066](https://github.com/python/typeshed/pull/17066) | `Merged` | `[colorful]` Replace `FloatInt` alias with `float \| int` |
| [open-telemetry/opentelemetry-python-contrib](https://github.com/open-telemetry/opentelemetry-python-contrib) | [#5424](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5424) | `Approved` | `aws-lambda` stable HTTP semantic conventions (`OTEL_SEMCONV_STABILITY_OPT_IN`) with query redaction |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#40688](https://github.com/openvinotoolkit/openvino/pull/40688) | `Open` | C++ PyTorch FE `aten::_fft_c2r` translator, 64-bit signal sizes, FP16 promotion, and tests (fixes [#40650](https://github.com/openvinotoolkit/openvino/issues/40650)) |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#40640](https://github.com/openvinotoolkit/openvino/pull/40640) | `Open` | Negative-axis support in `aten::take_along_dim` via `v12::ScatterElementsUpdate` |
| [Kotlin/ktfmt](https://github.com/Kotlin/ktfmt) | [#734](https://github.com/Kotlin/ktfmt/pull/734) | `Open` | Document preserving Git blame (`.git-blame-ignore-revs`) when adopting `ktfmt` |
<!-- PR_STATUS_TABLE:END -->

**Code review:** Edge-case review on [open-telemetry/opentelemetry-python#6003](https://github.com/open-telemetry/opentelemetry-python/pull/6003) (`Merged`, Dec 2026) flagging `BoundedAttributes` nested-dict mutability in cached `Resource.__hash__`.

### Stack & Technical Breadth

| Area | Stack |
| :--- | :--- |
| **Languages** | Python, TypeScript, C++, C, Java, Kotlin, SQL, Dart |
| **Frontend & Client** | React, Vite, Tailwind CSS, Three.js / WebGL2 / GLSL, Jetpack Compose (KMP), Flutter, JavaFX |
| **Backend & Data** | Node.js / Express, FastAPI, PostgreSQL (RLS, `pgvector`, ACID ledgers), H2, MySQL, SQLite / Room, Raw JDBC |
| **ML & Security** | PyTorch, OpenVINO, OpenTelemetry, TFLite, YOLO, MCP, Ed25519, RFC 8785, C2PA, SQL AST parsers, SSRF guards |

---

<sub><strong>Links:</strong> <a href="mailto:manojchowdary.kari@gmail.com">manojchowdary.kari@gmail.com</a> &nbsp;·&nbsp; <a href="https://github.com/manoj-ck2008">GitHub</a> &nbsp;·&nbsp; <a href="https://mindsmeet.vercel.app">MindsMeet</a> &nbsp;·&nbsp; Happy to talk systems engineering, applied AI, or open-source collaboration.</sub>
