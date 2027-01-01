<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img alt="Manoj Chowdary Kari" src="./assets/header-dark.svg" width="100%" />
</picture>

<br />

CS undergrad in Bengaluru. I build guardrails for AI agents that get too creative, tools that cross-check field evidence against basic physics, apps that refuse to need Wi-Fi, and scoped fixes for upstream open-source codebases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/activity-light.svg" />
  <img alt="GitHub Activity Snapshot" src="./assets/activity-dark.svg" width="100%" />
</picture>

### Selected Projects

#### [agent-enforcement-boundary](https://github.com/manoj-ck2008/agent-enforcement-boundary) &nbsp;·&nbsp; `TypeScript` `Python` `Apache-2.0`
Zero-dependency security layer between AI agents and real databases, MCP tools, and outbound HTTP. Parses SQL into an AST before it touches Postgres, blocks cloud-metadata SSRF, masks PII fields, locks duplicate writes, and signs tamper-evident receipts. Asking an LLM politely in the system prompt is not access control.
> `zero runtime deps` · [`attack conformance suite`](https://github.com/manoj-ck2008/agent-enforcement-boundary/blob/main/conformance/run.ts) · try locally: `npm run demo` *(not on npm yet, clone first)*

#### [shadowproof](https://github.com/manoj-ck2008/shadowproof) &nbsp;·&nbsp; `Python` `FastAPI` `React` `MIT`
Offline forensic engine that checks whether field photos, GPS coordinates, and weighbridge slips agree with solar geometry, energy math, perceptual image history, and C2PA provenance, then exports a signed proof archive. An audit tool should not need an API key to notice the sun was in the wrong sky.
> [`v2.0.0`](https://github.com/manoj-ck2008/shadowproof/releases/tag/v2.0.0) · `offline-first` · [`OpenSSF Scorecard`](https://scorecard.dev/viewer/?uri=github.com/manoj-ck2008/shadowproof)

#### [FieldLab](https://github.com/manoj-ck2008/FieldLab) &nbsp;·&nbsp; `Kotlin` `C++20` `Jetpack Compose` `JNI` `MIT`
Strictly offline Android room-survey instrument backed by scalar C++20 math over a 16 KB-aligned JNI bridge, SQLite v3, and privacy-enforced Exchange v2 exports. Flags bumped sensors, refuses to subtract mismatched phone orientations, and asks for zero internet, camera, or location permissions because a phone compass is not a radiation meter.
> `zero network perms` · `C++20 + JNI` · [`CI`](https://github.com/manoj-ck2008/FieldLab/actions/workflows/ci.yml)

#### [PromptOptimiser](https://github.com/manoj-ck2008/PromptOptimiser) &nbsp;·&nbsp; `Python` `Qwen3-1.7B` `SQLite FTS5` `Ollama` `Apache-2.0`
Local 1.7B Qwen3 prompt-compiler specialist paired with a zero-dependency `127.0.0.1` workbench, deterministic secret scrubbing, SQLite FTS5 notes, and GGUF/Ollama export trained on 100% synthetic data. Never executes your task or invents missing files; it just turns 2 a.m. rambling into a clean, constraint-locked prompt before the real model sees it.
> `100% synthetic` · `~1.1 GB Q4_K_M` · [`eval report`](https://github.com/manoj-ck2008/PromptOptimiser/blob/main/evaluation/RUN1_EVAL_REPORT.md)

#### [MindsMeet](https://mindsmeet.vercel.app) &nbsp;·&nbsp; `React` `Three.js` `Express` `PostgreSQL` *(live app, private repo)*
Live campus skill-exchange platform where time is the currency and PostgreSQL enforces the double-entry ledger, row-level security, and semantic mentor search. Opens with a custom WebGL2 and Rapier3D physics balance scale, mostly because a static hero section felt underwhelming.
> [`mindsmeet.vercel.app`](https://mindsmeet.vercel.app) · `WebGL2 + Rapier3D` · `PostgreSQL + pgvector`

#### [WasegMul](https://github.com/manoj-ck2008/WasegMul) &nbsp;·&nbsp; `Kotlin` `Jetpack Compose` `KMP` `TFLite` `MIT`
Point a phone camera at waste and get the right bin and disposal steps with zero network calls. Runs dual on-device EfficientNet classifiers alongside live YOLO detection, using Shannon entropy to arbitrate when the models disagree.
> `100% on-device` · `CameraX + YOLO` · [`architecture`](https://github.com/manoj-ck2008/WasegMul/blob/main/docs/architecture.md)

#### [placementEval](https://github.com/manoj-ck2008/placementEval) &nbsp;·&nbsp; `Java 21` `JavaFX` `PostgreSQL` `H2` `MIT`
JavaFX desktop placement-readiness studio built on raw JDBC, custom connection pooling, timed multi-format tests, portfolio scoring, and PDF exports. Talks to PostgreSQL or falls back cleanly to embedded H2 when campus Wi-Fi gives up.
> `raw JDBC + pooling` · [`architecture`](https://github.com/manoj-ck2008/placementEval/blob/main/docs/ARCHITECTURE_DIAGRAMS.md)

### Upstream Open Source

<!-- PR_STATUS_TABLE:START -->
| Repository | PR | Status | Scope |
| :--- | :--- | :--- | :--- |
| [open-telemetry/opentelemetry-lambda](https://github.com/open-telemetry/opentelemetry-lambda) | [#3135](https://github.com/open-telemetry/opentelemetry-lambda/pull/3135) | `Merged` | Add OTLP metrics, logs, and concurrent flush support to the Go Lambda sample (fixes [#1950](https://github.com/open-telemetry/opentelemetry-lambda/issues/1950)) |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#40640](https://github.com/openvinotoolkit/openvino/pull/40640) | `Merged` | Negative-axis support in `aten::take_along_dim` in C++ PyTorch frontend (fixes [#40637](https://github.com/openvinotoolkit/openvino/issues/40637)) |
| [python/typeshed](https://github.com/python/typeshed) | [#17066](https://github.com/python/typeshed/pull/17066) | `Merged` | `[colorful]` Replace `FloatInt` alias with `float \| int` |
| [open-telemetry/opentelemetry-python-contrib](https://github.com/open-telemetry/opentelemetry-python-contrib) | [#5424](https://github.com/open-telemetry/opentelemetry-python-contrib/pull/5424) | `Approved` | Stable HTTP semantic conventions opt-in for `aws-lambda` with query redaction |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#40688](https://github.com/openvinotoolkit/openvino/pull/40688) | `Open` | C++ PyTorch frontend `aten::_fft_c2r` translator and layer tests (fixes [#40650](https://github.com/openvinotoolkit/openvino/issues/40650)) |
| [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino) | [#41496](https://github.com/openvinotoolkit/openvino/pull/41496) | `Open` | C++ PyTorch frontend `aten::fmax` and `aten::fmin` support (part of [#41473](https://github.com/openvinotoolkit/openvino/issues/41473)) |
| [openvinotoolkit/openvino.genai](https://github.com/openvinotoolkit/openvino.genai) | [#5428](https://github.com/openvinotoolkit/openvino.genai/pull/5428) | `Open` | Fix repeated and missing `delta_tokens` in `TextParserStreamer` (fixes [#5420](https://github.com/openvinotoolkit/openvino.genai/issues/5420)) |
| [open-telemetry/opentelemetry-kotlin](https://github.com/open-telemetry/opentelemetry-kotlin) | [#2052](https://github.com/open-telemetry/opentelemetry-kotlin/pull/2052) | `Open` | Rate-limited conversion error reporting in protobuf exporters and compat layer |
| [open-telemetry/opentelemetry-kotlin](https://github.com/open-telemetry/opentelemetry-kotlin) | [#2051](https://github.com/open-telemetry/opentelemetry-kotlin/pull/2051) | `Open` | Isolate process-wide error handler in compat shutdown and resource tests |
| [Kotlin/ktfmt](https://github.com/Kotlin/ktfmt) | [#734](https://github.com/Kotlin/ktfmt/pull/734) | `Open` | Document preserving `git blame` across `ktfmt` migrations |
<!-- PR_STATUS_TABLE:END -->

<sub><strong>Code review:</strong> Flagged a nested-dict mutability edge case in cached <code>Resource.__hash__</code> on <a href="https://github.com/open-telemetry/opentelemetry-python/pull/6003">open-telemetry/opentelemetry-python#6003</a> (merged Dec 2026).</sub>

### Toolbelt

- **Languages:** Python, TypeScript, C++, C, Go, Java, Kotlin, SQL, Dart (mid)
- **Web, Mobile & Desktop:** React, Vite, Tailwind, Three.js / WebGL2, Jetpack Compose (KMP), Flutter, JavaFX
- **Backend, ML & Security:** Node.js, FastAPI, PostgreSQL, MySQL, SQLite (FTS5), PyTorch, OpenVINO, OpenTelemetry, Ollama / GGUF, TFLite, YOLO

---

<sub><strong>Say hi:</strong> <a href="mailto:manojchowdary.kari@gmail.com">manojchowdary.kari@gmail.com</a> &nbsp;·&nbsp; <a href="https://github.com/manoj-ck2008">GitHub</a> &nbsp;·&nbsp; <a href="https://mindsmeet.vercel.app">MindsMeet</a> &nbsp;·&nbsp; Open to systems, AI-infra, or full-stack internships, open-source mentorships, and talking weird bugs.</sub>
