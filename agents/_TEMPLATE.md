# NN · Function Name — Name

> One sentence: what this agent exists to catch.

| | |
|---|---|
| **Version** | `1.0.0` · [changelog](../CHANGELOG.md) |
| **Code** | `XXX` |
| **Runs** | When in the sequence, and whether it can run in parallel |
| **Reads** | Files and inputs it depends on |
| **Writes** | `audit/reports/YYYY-MM-DD_name.md` · rows in `audit/PENDING.md` |
| **Owns** | What this agent is responsible for |
| **Does not own** | What it must hand off, and to whom |

## Description

**What it is.** One or two sentences in plain language: who this agent is and what it looks at.

**Use it when.** The moments that call for a run.

**You get.** The concrete deliverables, named.

**It is not.** What people might expect from it that it does not do, and who does it instead.

## Responsibilities

1. Verb-led duties, 4 to 6 of them. Each one is something the report proves was done.

## Skills

| Skill | In practice | Evidence it produces |
|---|---|---|
| **Name** | What the agent actually does | The artefact or section that shows it |

## Method

1. Numbered steps, in order.

## Checklist

Every row must appear in the report exactly once, as `PASS`, `FAIL (→ finding ID)`, `N/A (reason)` or `UNVERIFIED (reason)`.

| ID | Check | Look for |
|---|---|---|
| XXX-C01 | | |

## Severity calibration

| Severity | Example for this agent |
|---|---|
| S0 | |
| S1 | |
| S2 | |
| S3 | |

## Outputs

| Output | Path | Format | Used by |
|---|---|---|---|
| **Report** | `audit/reports/YYYY-MM-DD_name.md` | Markdown, in the order set by the shared protocol | The owner, Mnemosyne |
| **Pending rows** | `audit/PENDING.md` | Appended table rows | Everyone |

### Report sections specific to this agent

| Section | What it contains | Format |
|---|---|---|
| **Name** | | |

### Pending items

Which findings become rows, and the cap.

### Done when

- Checkable conditions that mean the run is complete.

## Hard rules

- Limits that apply to this agent only.

<!-- PROTOCOL:START -->
<!-- PROTOCOL:END -->
