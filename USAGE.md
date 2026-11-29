# Using Argos

A step-by-step guide to running an audit round on your own project. For the rules every agent follows, see [CONTRACT.md](CONTRACT.md).

## 1 · Prepare the project you want audited

1. Copy [`examples/PRODUCT.example.md`](examples/PRODUCT.example.md) to the **root of your project** and rename it `PRODUCT.md`.
2. Fill in every required section: product, personas with goals, environments, ideal journeys, tone, languages, last-reviewed date. The glossary, pricing and jurisdiction sections make Harmonia, Peitho and Cerberus much sharper.
3. Decide how test accounts will be provided. Write *how*, never *what*. Credentials are given to the AI during the run and never saved.
4. List only hosts you own or are authorised to audit.

> **Why this matters:** the agents judge the product against `PRODUCT.md`. If it says nothing about tone, Harmonia cannot judge tone. If it lists no personas, Theseus has nobody to walk.

## 2 · Choose how Argos sits next to your project

| Option | How | When it fits |
|---|---|---|
| **Sibling clone** *(recommended)* | `git clone https://github.com/CodeByBrigido/Argos.git` next to your project | Cleanest: nothing from Argos enters your repo |
| **Copy the agents** | Copy the `agents/` folder into your project | You want the agents versioned with the project |
| **Git submodule** | `git submodule add https://github.com/CodeByBrigido/Argos.git tools/argos` | You want to pin an Argos version and update on purpose |

In every case the **output goes into your project's `audit/` folder**, never into Argos.

## 3 · Run a round

| Step | Agents | Notes |
|:-:|---|---|
| 1 | `01` Anaximander | Always first. Produces the map the others read. |
| 2 | `02` to `10` | Any order, or in parallel. Each writes its own report and its own IDs. |
| 3 | `11` Metis | Needs the map and three or more fresh reports. |
| 4 | `12` Mnemosyne | Last. Produces `audit/PRIORIDADES.md`. |

### Prompt template (one agent)

```text
You are running one Argos audit agent.

Agent file:   Argos/agents/06-accessibility-iris.md   (read it fully and follow it exactly)
Contract:     Argos/CONTRACT.md
Target repo:  ./my-project
Input mode:   A (live browser) at https://staging.example.com      [or B, or C: delete what does not apply]
Credentials:  I will paste test credentials when you ask. Never write them to any file.

Write only inside ./my-project/audit/. Do not edit product code. Do not write to the Argos repo.
When you finish, tell me the path of your report and the IDs you added to PENDENCIAS.md.
```

### Mode A: live browser

Use an assistant that can drive a browser. Give it the staging URL, tell it which persona and authentication state to use, and paste test credentials only when it asks.

### Mode B: screenshots and pasted HTML (chat-only assistants)

1. Paste the agent file, then your `PRODUCT.md`.
2. Attach screenshots named `<route-slug>__<state>__<viewport>.png` (for example `pricing__default__375.png`), and paste the HTML or text of the relevant pages.
3. Ask for the report and the new `PENDENCIAS.md` rows as **separate code blocks**.
4. Save them yourself as `audit/reports/YYYY-MM-DD_<agent>.md` and append the rows to `audit/PENDENCIAS.md`.

A chat assistant cannot write files in your repo, so you are the file system. That is fine; the formats are plain text.

### Mode C: repository code

Give the assistant access to the project. It derives routes, components and text from code and marks all of it **derived, not observed**. Use this to complement mode A, not to replace it.

### Running a whole round in one go

If your tool can run sub-agents, a single instruction is enough:

```text
Run an Argos round on ./my-project in mode A. Run agent 01 first. When it finishes,
run agents 02 to 10 in parallel, then 11, then 12. Each agent follows its own file in
Argos/agents/. Report the path of audit/PRIORIDADES.md when done.
```

## 4 · Read the results

1. Open **`audit/PRIORIDADES.md`**. The **Now** table is where to start.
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

- Read `audit/PENDENCIAS.md` once. Titles are written to stand alone and avoid private data, but you know your product best.
- Never keep credentials, tokens or personal data in `PRODUCT.md` or any report.

## 7 · Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| The agent stops and lists missing items | `PRODUCT.md` is missing or a required section is empty | Fill in what it lists |
| The agent asks for Anaximander first | There is no `audit/map/` | Run `01` first, or tell the agent to proceed without a map and accept lower confidence |
| Findings feel generic | `PRODUCT.md` is vague | Add personas, glossary, tone and concrete journeys |
| Many `UNVERIFIED` rows | Input mode B or C, or no test account | Move to mode A, or provide the missing input |
| Metis refuses to run | Fewer than three fresh reports, or no map | Run more auditors first |
| Two agents disagree | A real contradiction | Mnemosyne lists it under Contradictions; check the element yourself |
| `PENDENCIAS.md` looks long | Agents ran many times | Run `12`; it closes duplicates and marks stale items without deleting history |
| Pending IDs seem to jump | Each agent counts its own IDs | Expected: `P-HEP-007` follows `P-HEP-006` even if other agents added rows between |

## 8 · Keeping Argos healthy (maintainers)

```bash
python scripts/check_protocol.py          # verify agents are in sync, roster within cap, no personal data
python scripts/check_protocol.py --fix    # copy agents/_PROTOCOL.md into every agent file
```

The same check runs on every push and pull request.
