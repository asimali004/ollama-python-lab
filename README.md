<div align="center">

# Ollama Python SDK Lab

**Local model client contracts · grounded answers · safe streaming**

[Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/ollama-python-local-ai-engineering) · [Open notebook](./ollama-python-local-ai-engineering.ipynb) · [Practical project](#practical-project) · [All 13 workshops](https://github.com/asimali004/ai-engineering-api-notebooks)

[![Ollama Python SDK API tree — click to explore](api-tree-preview.svg)](https://asimali004.github.io/ai-engineering-api-notebooks/ollama.html)

**[Launch the interactive API map](https://asimali004.github.io/ai-engineering-api-notebooks/ollama.html)** — expand branches, search sections and inspect the learning tree.

</div>

## What is inside?

| Resource | Description |
| --- | --- |
| [Notebook](./ollama-python-local-ai-engineering.ipynb) | Original version-pinned workshop — clean runnable source |
| [Live API tree](https://asimali004.github.io/ai-engineering-api-notebooks/ollama.html) | Searchable tree with branch expansion and node inspector |
| [Offline API tree](./api-tree.html) | Self-contained HTML; download and open locally (GitHub displays source) |
| [Project](./project.py) | Local Evidence Desk, executable CLI |
| [Tests](./test_project.py) | Real SDK contract tests and independent evidence checks |
| [Requirements](./requirements.txt) | Exact SDK and companion dependency pins |

**Pinned main package:** `ollama==0.6.5`. The Python SDK is a client, not the Ollama runtime. Real SDK against HTTP fixtures; the separate Ollama runtime and weights are not assumed installed. All scoped entries tested or gated; actual SDK HTTP fixture, no real local model inference.

## Expandable API tree

**65 API/group nodes beneath the root**, taken from the same curated map as the interactive notebook navigator. Click any branch to open the hierarchy and find notebook sections. Native GitHub HTML details do not require JavaScript. This is an educational curriculum map, not an assertion of exhaustive API execution.

<ul>
<li><details><summary><strong>Ollama Python SDK</strong> <small>(65 descendants)</small></summary><ul>
<li><details><summary><strong>Installation and offline client</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>Install and inspect</strong> <small>[Section 1 · Notebook example]</small> — This guard installs exact Python SDK version only if needed; enable internet solely for package installation. A fresh kernel avoids imported old definitions. The client is not the inference runtime; it speaks HTTP to a server.</li>
<li><details><summary><strong>Offline fixture</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>Client</strong> <small>[Section 2 · Fixture]</small> — ollama.Client appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>AsyncClient</strong> <small>[Section 2 · Fixture]</small> — ollama.AsyncClient appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Generation, chat and streaming</strong> <small>(9 descendants)</small></summary><ul>
<li><details><summary><strong>Generate</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>Options</strong> <small>[Section 3 · Fixture]</small> — ollama.Options appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Chat and history</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>Message</strong> <small>[Section 4 · Fixture]</small> — ollama.Message appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Timing fields</strong> <small>[Section 5 · Fixture]</small> — Durations in the runtime API are nanoseconds. These values are synthetic and only demonstrate arithmetic.</li>
<li><strong>Streaming chat</strong> <small>[Section 6 · Fixture]</small> — Join content in order, and observe the completion flag.</li>
<li><strong>Streaming generation</strong> <small>[Section 7 · Fixture]</small> — Streaming delivers partial results; it does not necessarily lower total latency.</li>
</ul></details></li>
<li><details><summary><strong>Structured output, validation and tools</strong> <small>(6 descendants)</small></summary><ul>
<li><strong>Structured output</strong> <small>[Section 8 · Fixture]</small> — A schema guides the runtime. Independently validate the output.</li>
<li><strong>Negative validation</strong> <small>[Section 9 · Fixture]</small> — A malformed result should be rejected, not silently coerced.</li>
<li><strong>Tool calling</strong> <small>[Section 10 · Fixture]</small> — A model may propose a tool; the application validates and executes it.</li>
<li><details><summary><strong>Validate arguments and execute</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>Message</strong> <small>[Section 11 · Fixture]</small> — ollama.Message appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Embeddings and retrieval</strong> <small>(3 descendants)</small></summary><ul>
<li><strong>Embeddings</strong> <small>[Section 12 · Fixture]</small> — A single batched request can embed multiple texts. The vectors below are arbitrary fixtures.</li>
<li><strong>Retrieval by cosine</strong> <small>[Section 13 · Fixture]</small> — Use the same embedding model for queries and index, and check dimensions.</li>
<li><strong>Legacy embeddings</strong> <small>[Section 14 · Fixture]</small> — Use embed for new code. The older embeddings endpoint exists for compatibility.</li>
</ul></details></li>
<li><details><summary><strong>Model inventory and lifecycle</strong> <small>(4 descendants)</small></summary><ul>
<li><strong>Model inventory</strong> <small>[Section 15 · Reference]</small> — List shows installed models; ps shows running models. Here both report controlled fake data.</li>
<li><strong>Metadata</strong> <small>[Section 16 · Fixture]</small> — Inspect prompts, templates and supported capabilities before choosing a model.</li>
<li><strong>Pull and push (fixtures only)</strong> <small>[Section 17 · Fixture]</small> — A real pull downloads weights; a real push uploads a model. No transfer occurs here.</li>
<li><strong>Create, copy, delete (fixtures only)</strong> <small>[Section 18 · Fixture]</small> — These would modify a real model store. Use them deliberately. Our fixture never installs a model.</li>
</ul></details></li>
<li><details><summary><strong>Blob, images and web fixtures</strong> <small>(7 descendants)</small></summary><ul>
<li><strong>Blob upload (fixture only)</strong> <small>[Section 19 · Fixture]</small> — Hash and send a temporary local file; the bytes never leave memory.</li>
<li><details><summary><strong>Image encoding</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>Image</strong> <small>[Section 20 · Fixture]</small> — ollama.Image appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>model_dump</strong> <small>[Section 20 · Fixture]</small> — ollama.Image.model_dump appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>System One (fixture only)</strong> <small>[Section 21 · Fixture]</small> — Decision models may return constrained answers. Check real model/runtime support; this checks serialization, not decision quality.</li>
<li><strong>Web endpoints (mock only)</strong> <small>[Section 22 · Fixture]</small> — Actual hosted endpoints require authorization and may incur costs. These mock calls only use a dummy header; no internet.</li>
</ul></details></li>
<li><details><summary><strong>Errors, async and module APIs</strong> <small>(7 descendants)</small></summary><ul>
<li><details><summary><strong>Errors and interrupted streams</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>ResponseError</strong> <small>[Section 23 · Fixture]</small> — ollama.ResponseError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Async client parity</strong> <small>(2 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(1 descendants)</small></summary><ul>
<li><strong>AsyncClient</strong> <small>[Section 24 · Fixture]</small> — ollama.AsyncClient appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><strong>Module-level functions</strong> <small>[Section 25 · Fixture]</small> — These are aliases bound to the default client. Inspect their presence, but do not call them in this notebook because they lack the closed fixture.</li>
</ul></details></li>
<li><details><summary><strong>Optional runtime and exercises</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>Optional runtime setup (not executed)</strong> <small>[Section 26 · Gated]</small> — 1. Implement a regression test for a rejected tool call. 2. Calculate precision@k from retrieved and relevant IDs. 3. For a real model, compare prompts with and without system instructions; record model identifier, parameters, latency and measured…</li>
<li><strong>Exercise solutions</strong> <small>[Section 28 · Notebook example]</small> — The retrieval formula and assertions are deterministic and require no model.</li>
</ul></details></li>
<li><details><summary><strong>Typed telemetry, options and inventory</strong> <small>(13 descendants)</small></summary><ul>
<li><strong>Typed response telemetry: complete field round trips</strong> <small>[Section 29 · Notebook example]</small> — Construct explicit response records to demonstrate every documented telemetry attribute. All timing, probability and progress values below are invented; they carry no actual runtime measurement.</li>
<li><strong>Options field laboratory</strong> <small>[Section 30 · Notebook example]</small> — These values demonstrate serialization for all option fields in the pinned SDK. Model-dependent flags may be unsupported by actual runtimes. They are NOT recommended universal defaults and are not sent to a runtime.</li>
<li><details><summary><strong>Tool, decision and web models</strong> <small>(6 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(5 descendants)</small></summary><ul>
<li><strong>RequestError</strong> <small>[Section 31 · Notebook example]</small> — ollama.RequestError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>ResponseError</strong> <small>[Section 31 · Notebook example]</small> — ollama.ResponseError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>error</strong> <small>[Section 31 · Notebook example]</small> — ollama.RequestError.error appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>ollama.ResponseError.error</strong> <small>[Section 31 · Notebook example]</small> — ollama.ResponseError.error appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>status_code</strong> <small>[Section 31 · Notebook example]</small> — ollama.ResponseError.status_code appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
<li><details><summary><strong>Inventory: every pinned public client method and export</strong> <small>(3 descendants)</small></summary><ul>
<li><details><summary><strong>API symbols in examples</strong> <small>(2 descendants)</small></summary><ul>
<li><strong>Client</strong> <small>[Section 32 · Gated]</small> — ollama.Client appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
<li><strong>AsyncClient</strong> <small>[Section 32 · Gated]</small> — ollama.AsyncClient appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
</ul></details></li>
</ul>

## Practical project

### Local Evidence Desk

A note assistant should not invent answers when the source is missing. This small offline-first assistant retrieves ranked passages from five entirely fictional notes, requests a structured response using the real Ollama SDK, validates each source ID and exact quotation, and releases an answer only if it uses the verified evidence verbatim. Unsupported questions explicitly abstain, and partial streaming failures do not become answers.

```mermaid
flowchart TD
  A[Question] --> B[Lexical note retrieval]
  B --> C[Structured prompt and JSON schema]
  C --> D[Real Ollama SDK client]
  D --> E[Deterministic HTTP fixture by default]
  D -->|Explicit opt-in| F[Existing loopback runtime]
  E --> G[Assemble JSON or NDJSON chunks]
  F --> G
  G --> H[Validate schema and exact citations]
  H -->|Valid evidence| I[Quote-grounded answer]
  H -->|Insufficient evidence| J[Abstain]
  H -->|Error or altered evidence| K[Reject]
```

### Run locally

Use Python 3.12 and an isolated environment. Public package installation may require Internet access. Default execution requires no network endpoint, GPU, API key, subscription or separately installed model.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py
python project.py --stream
python project.py --question "How many days can exported logs be kept?"
python -m unittest -v
```

Windows activation: `.venv\Scripts\activate`.

### Optional local-runtime mode (not exercised)

If you already have an Ollama runtime listening at `127.0.0.1:11434` and a model installed locally:

```bash
ollama list
python project.py --local-model YOUR_EXISTING_LOCAL_MODEL_TAG --question "How many days can exported logs be kept?"
```

Enter an exact available local tag yourself. The project checks the local server's installed-model listing, rejects cloud-style or remote names, requires a positive reported model size, fixes the host to loopback and bypasses environmental proxies. It never pulls, creates, pushes or downloads models. This lab cannot guarantee that a separately configured runtime does not delegate processing; check its configuration and use synthetic data only. This optional mode is untested here; runtime, installed model, compatible structured-output behavior and hardware depend on the reader.

### Verified results

| Question | Result |
| --- | --- |
| How many days can exported logs be kept? | Supported: exactly 14 days; NOTE-01 verbatim |
| When does the grant review meeting begin? | Supported: 10:30 Tuesday; NOTE-02 verbatim |
| What does insurance cost? | Unsupported: empty answer and no citations |

**10/10 unittest tests passed** with the installed pinned SDK. The actual streaming CLI returned two supported and one unsupported answer. A separate run with connection guards installed before imports returned **zero socket connection attempts**.

Verified behaviors: real SDK request and JSON schema, correct exact evidence, unsupported answer, streaming equivalence, interrupted stream rejection, unknown citation and altered quote rejection, JSON/404 errors, concurrent async SDK streaming, and the local-model selection gate.

### Design and limitations

- The default `httpx.MockTransport` intercepts actual Ollama SDK HTTP requests. Outputs are deterministic fixtures, not evidence of model accuracy, inference latency, token throughput or live runtime behavior.
- Lexical overlap is intentionally transparent, not semantic embedding retrieval. It can miss paraphrases or select unrelated notes. The exact-quote verifier proves source membership and faithful quotation, not that the retrieved text is relevant or true.
- Supported responses may contain only exact retrieved note text; hallucinated citations, duplicate references, altered quotes and added claims are rejected. All notes are fictional; no private/user data is needed.
- An optional local model may still abstain or produce unacceptable structure; the validation and error paths keep such output from being represented as a verified answer.

## Study the API

The [Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/ollama-python-local-ai-engineering) provides the successful CPU fixture run and original API inventory. The [GitHub notebook](./ollama-python-local-ai-engineering.ipynb) is the exact clean source and links to twelve companion notebooks. Distinguish actual SDK call paths exercised against local HTTP fixtures, inspected metadata and untested native runtime behavior.

Main collection: [AI Engineering API Notebooks](https://github.com/asimali004/ai-engineering-api-notebooks) · [All interactive maps](https://asimali004.github.io/ai-engineering-api-notebooks/).

## Sources and responsible reuse

Versioned upstream documentation: [Ollama Python SDK](https://github.com/ollama/ollama-python/tree/v0.6.5), [Ollama API](https://docs.ollama.com/api). The notebook includes more specific references. The project uses original fictional notes. Upstream licenses and terms apply independently; this repository does not declare a repository-wide license.
