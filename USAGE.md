# Using Argos

A step-by-step guide to running an audit round on your own project. For the rules every agent follows, see [CONTRACT.md](CONTRACT.md).

## 1 · Prepare the project you want audited

1. Run the installer (section 2). It creates a blank `PRODUCT.md` at the root of your project if there is none; [`examples/PRODUCT.example.md`](examples/PRODUCT.example.md) shows a completed one.
2. Fill in every required section: product, personas with goals, environments, ideal journeys, tone, languages, last-reviewed date. The glossary, pricing and jurisdiction sections make Harmonia, Peitho and Cerberus much sharper.
3. Decide how test accounts will be provided. Write *how*, never *what*. Credentials are given to the AI during the run and never saved.
4. List only hosts you own or are authorised to audit.

> **Why this matters:** the agents judge the product against `PRODUCT.md`. If it says nothing about tone, Harmonia cannot judge tone. If it lists no personas, Theseus has nobody to walk.

## 2 · Install Argos into your project

An AI session opened in your project sees only that project. So the agents live **inside** it, in `.argos/`, and a short managed block in `AGENTS.md` tells any AI where they are.

```bash
git clone https://github.com/CodeByBrigido/Argos.git          # once, anywhere
python Argos/scripts/argos.py install ./my-project            # per project
```

| Command | What it does |
|---|---|
| `install <project>` | Copies the agents, `CONTRACT.md`, `CHANGELOG.md`, examples and templates into `.argos/`; writes `.argos/manifest.json` (Argos version, dates, per-agent versions, file hashes); adds the block to `AGENTS.md`; adds `audit/private/` to `.gitignore`; creates a blank `PRODUCT.md` if there is none |
| `update <project>` | Brings the installed copy to the current Argos. A file you edited inside `.argos/` is **kept** and reported as skipped; `--force` overwrites it |
| `status <project>` | Shows Argos installed vs available, each agent's version (installed vs available), and which files you modified |

Useful options: `--dry-run` (show, write nothing) · `--also CLAUDE.md GEMINI.md` (add the same block to the files other tools read) · `--no-product` (skip the blank `PRODUCT.md`).

**What it never does:** edit your code, write outside the five places above, or install into the Argos repository itself.

| Alternative | When it fits |
|---|---|
| Copy the `agents/` folder by hand | You cannot run Python. You lose `status` and `update`, so versions can drift unnoticed |
| Sibling clone, no install | A one-off audit where you point the AI at `Argos/agents/...` yourself. Works only if the AI can see both folders |

In every case the **output goes into your project's `audit/` folder**, never into Argos.

### Keeping it current

```bash
python Argos/scripts/argos.py status ./my-project     # what is outdated?
git -C Argos pull                                      # get the latest Argos
python Argos/scripts/argos.py update ./my-project     # bring the project up to date
```

Commit `.argos/` and `AGENTS.md` with your project so the exact agent versions that produced an audit are in its history.

## 3 · Run a round

| Step | Agents | Notes |
|:-:|---|---|
| 1 | `01` Anaximander | Always first. Produces the map the others read. |
| 2 | `02` to `10` | Any order, or in parallel. Each writes its own report and its own IDs. |
| 3 | `11` Metis | Needs the map and three or more fresh reports. |
| 4 | `12` Mnemosyne | Last. Produces `audit/PRIORITIES.md`. |

### Prompt template (one agent)

```text
You are running one Argos audit agent.

Agent file:   .argos/agents/06-accessibility-iris.md   (read it fully and follow it exactly)
Contract:     .argos/CONTRACT.md
Target repo:  ./my-project
Input mode:   A (live browser) at https://staging.example.com      [or B, or C: delete what does not apply]
Credentials:  I will paste test credentials when you ask. Never write them to any file.

Write only inside ./my-project/audit/. Do not edit product code. Do not edit anything inside .argos/.
When you finish, tell me the path of your report and the IDs you added to PENDING.md.
```

### Mode A: live browser

Use an assistant that can drive a browser. Give it the staging URL, tell it which persona and authentication state to use, and paste test credentials only when it asks.

### Mode B: screenshots and pasted HTML (chat-only assistants)

1. Paste the agent file, then your `PRODUCT.md`.
2. Attach screenshots named `<route-slug>__<state>__<viewport>.png` (for example `pricing__default__375.png`), and paste the HTML or text of the relevant pages.
3. Ask for the report and the new `PENDING.md` rows as **separate code blocks**.
4. Save them yourself as `audit/reports/YYYY-MM-DD_<agent>.md` and append the rows to `audit/PENDING.md`.

A chat assistant cannot write files in your repo, so you are the file system. That is fine; the formats are plain text.

### Mode C: repository code

Give the assistant access to the project. It derives routes, components and text from code and marks all of it **derived, not observed**. Use this to complement mode A, not to replace it.

### Running a whole round in one go

Use the installed Master file when the runtime can launch independent sub-agents and share the target workspace:

```text
Read .argos/agents/_MASTER.md and coordinate one real Argos audit round on ./my-project.
Input mode: A (live browser) at https://staging.example.com
Use only the authorised hosts and test accounts in PRODUCT.md. Ask me for credentials when needed; never save them.
```

The Master checks its capabilities before launching any agent. It runs Anaximander first, then specialists 02–05 and 06–09 in separate batches of at most four, then Peitho, Metis and Mnemosyne in order. It inspects reports and evidence, targets incomplete agents for up to two retries, and serializes accepted rows into `audit/PENDING.md`.

If the runtime cannot launch real independent agents, share the target files and inspect their written results, the Master returns `NOT RUN` and names the missing capability. It does not imitate multiple agents or fabricate reports. You can instead run each specialist file in its own real session and review each result yourself; that is not a completed Master-coordinated round.


## 4 · Read the results

1. Open **`audit/PRIORITIES.md`**. The **Now** table is where to start.
2. Open the report of any agent whose finding you want to understand. The first lines show its top three problems.
3. Check **Contradictions** and **Decisions needed**: these need a human.
4. After you fix something, re-run the agent that found it. When its report shows the fix, Mnemosyne closes the item with evidence.

## 5 · How often

| Moment | What to run |
|---|---|
| Every release | `01`, then the agents that cover what changed, then `12` |
| Monthly | A full round |
| After a redesign | A full round, with a new `PRODUCT.md` review first |
| When Mnemosyne shows a 🟡 or 🔴 in the coverage table | Re-run the stale agent |

## 6 · If your project is public

Everything in `audit/` becomes public. Before the first push:

- Add the private folder to `.gitignore`:

  ```gitignore
  audit/private/
  ```

- Read `audit/PENDING.md` once. Titles are written to stand alone and avoid private data, but you know your product best.
- Never keep credentials, tokens or personal data in `PRODUCT.md` or any report.

## 7 · Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| The agent stops and lists missing items | `PRODUCT.md` is missing, or a required section is empty or only says `TODO` | Fill in what it lists |
| An AI does not find the agents | It did not read `AGENTS.md` | Tell it: "read `.argos/agents/<file>.md` and follow it", or re-run `install --also CLAUDE.md` for tools that read another file name |
| A report was written by an old agent version | The project was audited before an update | `status` shows the installed versions; re-run the agent after `update`. Mnemosyne marks such reports with 🔄 |
| The agent asks for Anaximander first | There is no `audit/map/` | Run `01` first, or tell the agent to proceed without a map and accept lower confidence |
| Findings feel generic | `PRODUCT.md` is vague | Add personas, glossary, tone and concrete journeys |
| Many `UNVERIFIED` rows | Input mode B or C, or no test account | Move to mode A, or provide the missing input |
| Metis refuses to run | Fewer than three fresh reports, or no map | Run more auditors first |
| Two agents disagree | A real contradiction | Mnemosyne lists it under Contradictions; check the element yourself |
| `PENDING.md` looks long | Agents ran many times | Run `12`; it closes duplicates and marks stale items without deleting history |
| Pending IDs seem to jump | Each agent counts its own IDs | Expected: `P-HEP-007` follows `P-HEP-006` even if other agents added rows between |

## 8 · Keeping Argos healthy (maintainers)

```bash
python scripts/check_protocol.py          # protocol in sync, roster within cap, versions and changelog consistent, no personal data
python scripts/check_protocol.py --fix    # copy agents/_PROTOCOL.md into every agent and regenerate the README roster
```

When you change an agent: bump its `Version` row, add its row to the new section of `CHANGELOG.md`, and update `VERSION` for a release. The rules are in [CONTRACT.md §12](CONTRACT.md).

The same check runs on every push and pull request.
