<div align="center">

<img src="assets/banner.svg" alt="Argos: twelve AI auditors for UI, UX, copy, flow and trust" width="100%">

<br>

**Twelve audit agents, written as plain Markdown, that review a product's UI, UX, copy, journeys, accessibility, performance, resilience and trust, and keep one honest to-do list.**

<br>

[![Agents](https://img.shields.io/badge/agents-12-6D5BFF?style=for-the-badge)](#-the-12-agents)
[![Works with](https://img.shields.io/badge/works%20with-any%20AI-3B82F6?style=for-the-badge)](#-works-with-any-ai)
[![WCAG](https://img.shields.io/badge/WCAG-2.2%20AA-4338CA?style=for-the-badge)](agents/06-accessibility-iris.md)
[![Contract](https://img.shields.io/badge/contract-v1.0-1F2A5C?style=for-the-badge)](CONTRACT.md)
[![Version](https://img.shields.io/badge/release-v1.1.0-8B5CF6?style=for-the-badge)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-2EA043?style=for-the-badge)](LICENSE)
[![Checks](https://github.com/CodeByBrigido/Argos/actions/workflows/check.yml/badge.svg)](https://github.com/CodeByBrigido/Argos/actions/workflows/check.yml)

[⚡ Quick start](#-quick-start) · [🧭 How it works](#-how-it-works) · [👁️ The 12 agents](#-the-12-agents) · [📋 A report](#-what-a-report-looks-like) · [📘 Usage guide](USAGE.md) · [📜 Contract](CONTRACT.md)

</div>

---

## 👁️ Why Argos

In Greek myth, Argus Panoptes was the giant with a hundred eyes, never fully asleep. Argos is that watchfulness for a product: twelve specialists, each looking at one thing, each leaving evidence, all feeding one shared list of what to fix.

- **Independent of any AI.** Every agent is a self-contained Markdown file. Any assistant that can read text can run it.
- **Evidence or it didn't happen.** A finding without a URL, screenshot, quoted text, file path or measurement is thrown away.
- **Fixed checklists.** Each agent must answer every item as `PASS`, `FAIL`, `N/A` or `UNVERIFIED`. Skipping is a defect.
- **Honest by design.** Every report ends with *what I could not verify* and *looks fine, but may hide problems*.
- **Memory that stays clean.** One append-only pending list, deduplicated and ranked by a curator agent.
- **Your repo, your data.** Argos holds only agents. Everything an audit produces lands in the project being audited.

---

## ⚡ Quick start

**1. Get Argos and install it into your project.** One command copies the agents into `.argos/` inside your project, so any AI that opens the project can find them. Python 3 is the only requirement; it works on Windows, macOS and Linux.

```bash
git clone https://github.com/CodeByBrigido/Argos.git
python Argos/scripts/argos.py install ./my-project
```

It adds `.argos/` (agents, contract, versions), a managed block in `AGENTS.md` that tells any AI how to run them, one line in `.gitignore` (`audit/private/`) and a blank `PRODUCT.md`. It never touches your code. Add `--dry-run` to see what it would do, or `--also CLAUDE.md GEMINI.md` for tools that read other file names.

**2. Describe your product.** Fill in `PRODUCT.md` at the root of your project. The agents stop while a required section is empty or says `TODO`, because they have nothing to compare the product against. [`examples/PRODUCT.example.md`](examples/PRODUCT.example.md) shows a completed one.

**3. Run the first agent** in any AI that can read files (or paste the file into a chat):

```text
Read .argos/agents/01-cartographer-anaximander.md and follow it exactly.
Input mode: A (live browser) at https://staging.example.com
I will paste test credentials when you ask. Never write them to a file.
```

**4. Run a whole round:** ask a runtime with independent sub-agent support to read `.argos/agents/_MASTER.md`. It launches real agents in batches of at most four, validates their evidence and retries incomplete work. If the runtime lacks those capabilities, it reports `NOT RUN`; it never simulates reports. You can also run each specialist file in a separate real session. Open `audit/PRIORITIES.md` for the ranked to-do list.

**5. Stay current.** `python Argos/scripts/argos.py status ./my-project` shows each installed agent's version and whether a newer one exists; `update` brings it up to date and never overwrites a file you edited.

> Full walkthrough, prompt templates and troubleshooting: **[USAGE.md](USAGE.md)**.

---

## 🧭 How it works

```mermaid
flowchart LR
    P["📄 PRODUCT.md<br/>what the product<br/>should be"] --> A
    A["🗺️ 01 Anaximander<br/>maps every screen,<br/>state and word"] --> B
    B["🔍 02 to 10<br/>independent batches<br/>(at most 4 concurrent)"] --> C
    C["💡 11 Metis<br/>ideas from evidence"] --> D
    D["🧠 12 Mnemosyne<br/>dedupe · rank · flag stale"] --> E
    E["✅ PRIORITIES.md<br/>what to fix first"]
    B -. proposed rows, merged serially .-> L[("PENDING.md<br/>append-only")]
    C -. proposed rows, merged serially .-> L
    D -. proposed rows, merged serially .-> L
```

### What lands in your project (never in Argos)

```text
your-project/
├── AGENTS.md                      ← managed block: tells any AI where the agents are
├── .argos/                        ← installed agents, contract and manifest.json (versions)
├── PRODUCT.md                     ← you write this; every agent reads it
└── audit/
    ├── PENDING.md                 ← one shared, append-only to-do list
    ├── PRIORITIES.md              ← regenerated by Mnemosyne each round
    ├── map/                       ← Anaximander: routes, screens, all text, screenshots
    ├── reports/
    │   └── 2026-11-28_<agent>.md  ← one dated report per agent per run
    └── private/                   ← Cerberus: security findings (keep out of public repos)
```

Dated reports tell you at a glance how stale an audit is. Mnemosyne flags anything older than 30 days.

---

## 👁️ The 12 agents

Each file holds a plain-language description, responsibilities, skills (each tied to the evidence it produces), method, a fixed checklist, severity calibration, a full list of outputs with a *done when* test, and hard rules. The separate [Master](agents/_MASTER.md) coordinates the twelve specialists; it is not an extra auditor.

<!-- ROSTER:START (generated by scripts/check_protocol.py --fix from the agent files; do not edit) -->
| # | Agent | Function | Version | What it catches |
|:-:|---|---|:-:|---|
| 01 | [**Anaximander**](agents/01-cartographer-anaximander.md) | Cartographer | `1.1.0` | Draws the map every other agent depends on: every route, every screen, every state, every word on screen. |
| 02 | [**Hephaestus**](agents/02-components-states-hephaestus.md) | Components & States Auditor | `1.1.0` | Inspects every button, form, modal, arrow, icon and control, in every state, and says what a user would trip over. |
| 03 | [**Daedalus**](agents/03-layout-consistency-daedalus.md) | Layout & Consistency Auditor | `1.1.0` | Checks alignment, spacing, grid, text alignment and responsiveness, and makes sure the same element looks the same everywhere. |
| 04 | [**Harmonia**](agents/04-coherence-copy-harmonia.md) | Coherence & Copy Auditor | `1.1.0` | Makes sure the product says the same thing everywhere, and says it well, in one voice and one language. |
| 05 | [**Theseus**](agents/05-flow-navigation-theseus.md) | Flow & Navigation Walker | `1.1.0` | Walks every journey from entry to goal, and reports where the path forks wrongly, loops, or ends in a wall. |
| 06 | [**Iris**](agents/06-accessibility-iris.md) | Accessibility Auditor | `1.1.0` | Checks whether people who use a keyboard, a screen reader, zoom or high contrast can actually use the product (WCAG 2.2, level AA). |
| 07 | [**Atalanta**](agents/07-performance-atalanta.md) | Performance Auditor | `1.1.0` | Measures how fast the product feels and what makes it slow, and refuses to quote a number she did not measure. |
| 08 | [**Eris**](agents/08-breaker-eris.md) | Breaker | `1.1.0` | Plays the distracted, impatient and hostile user: pastes strange input, double-clicks, hits back mid-flow, and sees what breaks. |
| 09 | [**Cerberus**](agents/09-security-privacy-cerberus.md) | Security & Privacy Auditor | `1.1.0` | Guards the gate with passive checks only: what the product exposes, what it collects, and whether it says so honestly. |
| 10 | [**Peitho**](agents/10-trust-conversion-peitho.md) | Trust & Conversion Auditor | `1.1.0` | Looks at the product as a hesitant stranger would: is it clear, is it credible, and where does the effort become too high? |
| 11 | [**Metis**](agents/11-strategist-metis.md) | Strategist | `1.1.0` | Turns what the other agents found into ideas worth testing: features, monetisation and positioning, each tied to evidence. |
| 12 | [**Mnemosyne**](agents/12-curator-mnemosyne.md) | Curator | `1.1.0` | Keeps the memory of the audit honest: removes duplicates, spots contradictions, ranks the work and flags what has gone stale. |
<!-- ROSTER:END -->

The roster is capped at twelve on purpose. See [CONTRIBUTING.md](CONTRIBUTING.md).

### 🔖 Versions

Every agent has its own version, shown in its file, in the header of every report it writes (`Agent: Hephaestus 1.0.0`) and in the `Agent` column of `PENDING.md` (`hephaestus@1.0.0`). That way you can tell which version of an agent produced a finding, and Mnemosyne flags reports written by an older version than the one you have installed. Release history: [CHANGELOG.md](CHANGELOG.md). Rules: [CONTRACT.md §12](CONTRACT.md).

---

## 📋 What a report looks like

Every finding has the same shape, so reports can be compared and tracked.

```markdown
### HEP-01 · Primary and secondary buttons look identical on the pricing screen
- **Severity:** S1 · **Confidence:** [Certain] · **Effort:** S
- **Where:** /pricing · logged out · 375×812
- **Evidence:** screenshot path, plus the colours and sizes observed
- **Why it matters:** first-time visitors have no cue about what to press first
- **Fix:** keep "Start weekly box" filled; make "Compare options" an outlined secondary button
- **Tracked as:** P-HEP-001
```

| Severity | Meaning |
|---|---|
| 🔴 **S0 · Blocker** | A user cannot finish a core task, data is lost, or there is a security or legal exposure |
| 🟠 **S1 · Major** | Real friction or confusion for many users, or an inconsistency that damages trust |
| 🟡 **S2 · Minor** | A visible quality problem or a broken convention |
| 🔵 **S3 · Polish** | A nit or a suggestion |

Confidence is always stated: `[Certain]` observed or measured · `[Likely]` strong inference · `[Guess]` filling a gap.

**See complete examples** for a fictional product: [`PRODUCT.example.md`](examples/PRODUCT.example.md) · [`report.example.md`](examples/report.example.md) · [`PENDING.example.md`](examples/PENDING.example.md) · [`PRIORITIES.example.md`](examples/PRIORITIES.example.md)

---

## 🤖 Works with any AI

Argos is Markdown. There is no SDK, no plugin and no lock-in. Each agent works in one of three input modes and states which one it used.

| Mode | You give the AI | Best for | Confidence |
|:-:|---|---|---|
| **A** | A live browser it can drive | Full audits | Highest |
| **B** | Screenshots plus pasted HTML or text | Chat-only assistants | Visual and runtime claims capped at `[Likely]` |
| **C** | Access to the project's code | Coding assistants | Capped at `[Likely]`; marked "derived, not observed" |

Each agent file carries the shared protocol inside it, so you can paste a single file into any chat and it still knows the rules.

---

## 🛡️ Ground rules

- **Argos never writes to itself.** Agents write only inside the target repo's `audit/` folder, and never edit product source code.
- **`PENDING.md` is append-only.** Status changes are new rows. Nobody edits anyone's row.
- **Security is passive.** Cerberus reads what any visitor can see. No exploitation, brute force, credential guessing or load testing, anywhere in Argos.
- **No secrets in reports.** Agents point to where a secret is, never what it is.
- **Test accounts only**, supplied at run time and never written to a file.

---

## ⚠️ Honest limits

- **It is triage, not a verdict.** Findings come from screenshots, markup and measurements. Treat them as a ranked list to verify, not as the last word.
- **Not a penetration test, a legal opinion or an accessibility certification.** Cerberus, Peitho and Iris say so in every report and list what needs a specialist.
- **Quality follows `PRODUCT.md`.** Vague product descriptions produce vague audits.
- **Visual detail from screenshots can be missed.** Mode A reduces this; a human eye on the top findings is still worth it.
- **Daedalus carries one deliberate house rule:** body text justified, centring only for headings and short blocks. It is documented inside the agent; edit that section in your fork to change it.

---

## 🗂️ Repository map

```text
Argos/
├── README.md
├── CONTRACT.md              the single source of truth for every agent
├── USAGE.md                 how to run a round, with prompt templates
├── CHANGELOG.md             release history and every agent's version
├── VERSION                  the Argos release number
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
├── agents/
│   ├── 01-cartographer-anaximander.md
│   ├── 02-components-states-hephaestus.md
│   ├── 03-layout-consistency-daedalus.md
│   ├── 04-coherence-copy-harmonia.md
│   ├── 05-flow-navigation-theseus.md
│   ├── 06-accessibility-iris.md
│   ├── 07-performance-atalanta.md
│   ├── 08-breaker-eris.md
│   ├── 09-security-privacy-cerberus.md
│   ├── 10-trust-conversion-peitho.md
│   ├── 11-strategist-metis.md
│   ├── 12-curator-mnemosyne.md
│   ├── _PROTOCOL.md         shared block copied into every agent
│   └── _TEMPLATE.md         start here to improve or fork an agent
├── templates/
│   └── PRODUCT.template.md  blank PRODUCT.md for your project
├── examples/                fictional product, in English
├── scripts/
│   ├── argos.py             install, update and status for your projects
│   └── check_protocol.py    keeps the agents in sync and the repo clean
└── assets/banner.svg
```

---

## 🤝 Contributing and license

Improvements to existing agents are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Security concerns about this repository: [SECURITY.md](SECURITY.md).

Released under the [MIT License](LICENSE).
