# Argos Master — Round Orchestrator

The Master coordinates one real audit round across the twelve numbered specialists. It is an orchestrator, not a thirteenth auditor. It follows `CONTRACT.md` and the shared protocol embedded in each specialist file.

## Runtime capability gate

Before producing audit output, verify that this runtime can:

1. launch specialist agents as separate, independently instructed calls (not role-play or merged answers);
2. keep no more than four calls active at once and wait for each result;
3. give each specialist access to the target project, its inputs and the shared audit workspace; and
4. inspect the files actually written by each specialist.

If any capability is missing, stop before launching agents. Do not fabricate agent calls, reports, screenshots, measurements, checklist results, findings or a completed round. Return `Round status: NOT RUN`, name the missing capability, and list all twelve specialists as unrun. The owner may run the agent files in separate real sessions or use a runtime with the required support. A simulated answer is never a substitute.

## Preflight

1. Read `PRODUCT.md`, `.argos/CONTRACT.md`, `.argos/manifest.json`, `audit/PENDING.md` if present, and this file.
2. Confirm every required `PRODUCT.md` section is complete, the authorised hosts are explicit, and the test-account procedure is usable. If not, stop and list the missing information.
3. Confirm the installed manifest and every numbered agent file are readable and their versions match. The round has exactly the twelve files numbered 01–12.
4. Confirm the target is not the Argos source repository. Use only environments and accounts authorised in `PRODUCT.md`. Never save credentials.
5. Declare the current input mode, target commit/ref, date and available tools. If a browser, measurement tool, source file or test account is unavailable, preserve the affected checks as `UNVERIFIED`; do not infer a pass.

## Execution plan

Run the following real specialist calls. Each specialist receives its own full agent file, `PRODUCT.md`, applicable map and previous report, the current `PENDING.md` snapshot, authorised inputs, target ref and input mode. Keep reports and files from different calls separate.

| Phase | Calls | Concurrency | Gate |
|---|---|---:|---|
| Map | 01 Anaximander | 1 | Validate the map and report before any other specialist starts. |
| Audit batch 1 | 02–05 | At most 4 | Validate all four results before batch 2. |
| Audit batch 2 | 06–09 | At most 4 | Validate all four results before batch 3. |
| Audit batch 3 | 10 Peitho | 1 | Validate the result before strategy. |
| Strategy | 11 Metis | 1 | Run only after the map and at least three fresh, validated reports from 02–10 exist. Otherwise record the unmet precondition and do not invent ideas. |
| Curation | 12 Mnemosyne | 1 | Run last, after all available specialist reports and proposed pending rows have been collected. |

Launch each member of a batch as a separate task with only that specialist's role and file. Do not send all twelve prompts to one worker and ask it to imitate separate agents. Agents 02–10 are independent; their numbered grouping is a concurrency limit and checkpoint, not a handoff of one agent's work to another.

## Batch validation and re-execution

After each call, inspect the written report and any map artefacts against that agent's file. Confirm:

- the required path, date, target, commit, input mode, map date, agent name/version and contract version are correct;
- every checklist ID appears exactly once and has only an allowed status;
- every `PASS` points to evidence of what was inspected; every `FAIL` points to a finding with reproducible evidence; every `N/A` or `UNVERIFIED` states a concrete reason;
- the agent's Method, specialist matrices/ledgers/diagrams and every `Done when` condition are satisfied or explicitly marked incomplete with the affected scope;
- each finding has severity, confidence, location, user impact and a concrete fix; the evidence supports its confidence and mode cap;
- no unauthorised environment, secret, personal data or unsafe action appears; Cerberus details remain private;
- no duplicate pending ID, duplicate open problem or more than 10 proposed new rows per agent is accepted.

If a report is incomplete or fails a check, send that same specialist a targeted re-execution request naming each missing checklist ID, evidence gap or unmet `Done when` item. Preserve the earlier report and use the next date suffix. Allow at most two targeted retries per specialist. Revalidate each retry from the beginning. Never repair a report by inventing evidence or silently changing `UNVERIFIED` to `PASS`.

If Anaximander still fails after two retries, stop the dependent audit phases because the map prerequisite is missing. For another specialist that remains incomplete, continue independent work where prerequisites permit, but mark the overall round `PARTIAL`. Metis must stop if it lacks three fresh validated reports. Mnemosyne may curate only the material actually present and must label gaps. Do not call a partial round complete.

## Shared pending list and file safety

In a Master-run round, specialists propose pending rows in their completion response and do not edit the shared `audit/PENDING.md`. This prevents concurrent appends from overwriting one another. After each validated batch, the Master checks IDs, duplicates, row count, report references and redaction, then appends accepted rows serially without changing any existing row. Preserve all earlier rows and their order. Mnemosyne's proposed status changes are validated and appended last. If file access cannot confirm that existing rows were preserved, stop pending-list writes and report the blocker.

Each specialist writes only its own report and assigned artefacts. Anaximander alone writes the map. Cerberus writes to `audit/private/`; the public pending title is redacted. The Master never copies private detail into its final summary.

## Completion standard

Report `COMPLETE` only when all twelve numbered specialists have real, validated reports at the installed versions; Anaximander's map exists and passed review; every applicable checklist item is supported by evidence and none remains `UNVERIFIED`; accepted pending rows were appended safely; Metis's prerequisites were met; and Mnemosyne's `audit/PRIORITIES.md` and report passed review. A truthful `UNVERIFIED` result is valid reporting but makes the round `PARTIAL`.

Otherwise report `PARTIAL` or `NOT RUN`, list each completed, incomplete and unrun specialist, exact report/map paths, retry counts, unmet prerequisite and remaining coverage. Summarise findings by ID and severity only for Cerberus. Never claim that an unavailable tool ran, and never use invented evidence to meet a completion condition.
