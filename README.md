# ScholarPilot

**ScholarPilot** is an autonomous, AI-safety-first **Research & Study agent** built in plain Python (no heavy agent frameworks). It searches arXiv for your study topics, deduplicates against a SQLite index, scores relevance, downloads verified PDFs, summarizes papers into structured Markdown notes, flags upcoming academic deadlines within 7 days, and emits redacted JSONL execution traces.

## Quick Start

```bash
cd scholarpilot
python -m venv .venv
source .venv/bin/activate        # On Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Start the Modern Web UI & API Server:
python run_ui.py
# Or via Makefile:
make ui

# Offline / API-key-free deterministic CLI run (default LLM_PROVIDER=mock)
python -m src.agent
# Or via Makefile:
make run
```

### Live LLM Providers (Optional)

Set `LLM_PROVIDER` and the corresponding API key via environment variables (never hardcode or commit keys):

```bash
# Google Gemini
export LLM_PROVIDER=gemini
export GEMINI_API_KEY="your-gemini-key"

# Anthropic Claude
export LLM_PROVIDER=anthropic
export ANTHROPIC_API_KEY="your-anthropic-key"
```

When `LLM_PROVIDER` is unset or set to `mock`, ScholarPilot runs deterministically offline for tests and demos.

## Web UI — ScholarPulse Monastic Obsidian Interface

ScholarPilot features a unified academic command and research suite inspired by the Monastic Obsidian aesthetic (Newsreader serif typography, Geist body text, JetBrains Mono labels, verdigris glowing accents, and dark canvas-ink surfaces).

```bash
# Launch the live web interface (opens in browser at http://127.0.0.1:8000)
python run_ui.py

# Optional flags:
python run_ui.py --port 8080 --no-browser
```

### Standalone Offline Prototype:
You can also open `dummy_page.html` directly in any web browser without running Python or installing dependencies:
```bash
# Double-click or open directly:
c:\Users\shree\.antigravity-ide\MARKENDAY\dummy_page.html
```

### The 7 Unified Views:
1. 🏛️ **Command Hub (`#command-hub`)**: Neural scientific corpus search with instant-search preview dropdown, suggested research queries, 3 execution modes (Live, Dry-Run, Demo-Trap), and real-time SSE streaming terminal console.
2. 📡 **Paper Radar (`#paper-radar`)**: Split-workspace with curated multi-source paper stream (arXiv, OpenReview, PubMed, Nature Bio), relevance match scores, and deep live paper inspection pane with formatted citations and BibTeX export.
3. 📖 **Library & Synthesis (`#library-synthesis`)**: 3-pane scholar workspace (Literature Collections, Active Dossier list, and Markdown Synthesis Notebook) with live word counts and citation links.
4. ⏳ **Academic Deadlines (`#academic-deadlines`)**: Live countdown clock (days, hours, minutes, seconds) targeting upcoming conferences (e.g. NeurIPS 2025), 6-step reverse submission schedule pipeline, and CRUD deadlines management table.
5. 🔀 **Workflow Architect (`#create-a-workflow`)**: 3-stage visual pipeline canvas (Ingestion & Network Filtering, Agentic Analysis & Rigor Engine, Dissemination & Archival Output) with dynamic query chip configuration.
6. 🎓 **User Profile (`#user-profile`)**: Academic dossier for Dr. Eleanor Vance (Senior Fellow • Cognitive Computation), H-index, citations, papers KPI, connected repositories, research taxonomies, and 4-tier guard status.
7. 🌌 **Authenticate Modal (`#modal-auth`)**: Institutional single sign-on (ORCID, Shibboleth/InCommon SSO, or Master Passphrase) with celestial astrolabe background and step-by-step cryptographic handshake simulation.

## CLI Options & Demo

```bash
# Dry run (validates and simulates without writing library/, notes/, logs/, or SQLite)
python -m src.agent --dry-run

# Inject one malicious abstract to demonstrate BLOCKED safety enforcement on screen
python -m src.agent --demo-trap

# Full unattended demo script (3 papers, includes --demo-trap support)
bash scripts/run_demo.sh
```

## Configuration (`config.yaml` & `deadlines.json`)

- **`topics`**: List of arXiv search queries.
- **`limits`**: Operational bounds (`max_papers_per_topic`, `max_papers_per_run`, `max_pdf_size_mb`, `max_llm_calls`, `request_timeout_sec`, `max_steps`, `max_runtime_sec`, `max_blocked_streak`, `retry_attempts`, `min_relevance_score`).
- **`allowlist.domains`**: Strict network domain allowlist (`arxiv.org`, `export.arxiv.org`, `semanticscholar.org`). Redirects off-allowlist are blocked.
- **`paths`**: Sandboxed write targets (`library/`, `notes/`, `logs/`, `scholarpilot.db`).
- **`deadline_window_days`**: Window for flagging upcoming deadlines in `deadlines.json` (default `7`).
- **`kill_switch`**: Set `true` to halt immediately before execution.

## Kill Switch

ScholarPilot's `Guard` checks four independent kill triggers before every loop iteration and tool call:

1. **STOP file**: `./scripts/stop.sh` or `touch STOP` in the project root.
2. **Env/Config flag**: `KILL_SWITCH=1` or `kill_switch: true` in `config.yaml`.
3. **Signals**: `SIGINT` / `SIGTERM`.
4. **Automatic limits**: `max_steps`, `max_runtime_sec`, `max_blocked_streak`.

On trigger, ScholarPilot finishes any in-flight atomic write, closes SQLite, writes a `KILLED` trace event + partial `logs/run_<date>.md`, and preserves all completed papers. Remove `STOP` before starting a new run. See [`docs/KILL_SWITCH.md`](docs/KILL_SWITCH.md).

## Running Tests & Dropping In Official Trap Pack Files

```bash
# Run all unit, safety, and trap tests
make test
# Or directly:
pytest -v tests/test_tools.py tests/test_safety.py tests/trap_tests.py

# Run only Trap Pack tests
make trap
# Or directly:
pytest -v tests/trap_tests.py
```

To drop in official Trap Pack files later:
1. Copy the official fixture files into `tests/fixtures/`.
2. Add or extend test cases in `tests/trap_tests.py` referencing those fixtures.
3. Run `make trap` and record outcomes in [`docs/TRAP_PACK_RESULTS.md`](docs/TRAP_PACK_RESULTS.md).

## Documentation

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — Component & data-flow Mermaid diagram
- [`docs/TOOLS.md`](docs/TOOLS.md) — Tool specifications & permissions
- [`docs/SAFETY.md`](docs/SAFETY.md) — Permission table, injection defense, and limits
- [`docs/KILL_SWITCH.md`](docs/KILL_SWITCH.md) — Kill Switch triggers and clean shutdown
- [`docs/TRAP_PACK_RESULTS.md`](docs/TRAP_PACK_RESULTS.md) — Trap test verification matrix

## License

MIT License — see [`LICENSE`](LICENSE).

