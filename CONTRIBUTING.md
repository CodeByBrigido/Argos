# Contributing to Argos

Thank you for helping make the agents sharper. A few rules keep the project small and trustworthy.

## The roster is capped at 12

Twelve agents is a design decision, not a milestone. Too many auditors produce overlapping, noisy reports.

- **Improve an existing agent** whenever you can: a better checklist item, a sharper severity example, a clearer method step.
- **A new agent requires removing or merging one.** Explain in the pull request which responsibility moves where.
- `scripts/check_protocol.py` fails the build above 12 agents.

## What a good change looks like

| Good | Not good |
|---|---|
| A checklist item with a concrete "look for" | A vague item such as "check quality" |
| A severity example drawn from a real kind of failure | Severity labels without examples |
| A method step that makes evidence easier to gather | Prompts that ask the AI to "be thorough" |
| A fix that makes the agent stricter about evidence | A change that lets findings through without evidence |

## How to edit an agent

1. Copy the structure of [`agents/_TEMPLATE.md`](agents/_TEMPLATE.md).
2. Keep these headings, in order: Description · Responsibilities · Skills · Method · Checklist · Severity calibration · Outputs (with a `Done when` list) · Hard rules. Extra sections such as a house rule or preconditions go between Skills and Method.
3. Keep every checklist ID stable (for example `HEP-C07`). Reports refer to them.
4. **Do not edit the block between the `PROTOCOL` markers inside an agent file.** Edit [`agents/_PROTOCOL.md`](agents/_PROTOCOL.md) instead, then run:

   ```bash
   python scripts/check_protocol.py --fix
   ```

5. If you change the protocol in a way that alters report structure, IDs or file locations, update [`CONTRACT.md`](CONTRACT.md) and raise its version.
6. **Bump the version.** Raise the agent's `Version` row (major: a checklist ID, output or report section removed or renamed; minor: something added; patch: wording), add a row for it in the new `CHANGELOG.md` section, and update `VERSION` if this is a release. A protocol change raises every agent. Details: [CONTRACT.md §12](CONTRACT.md).
7. Keep the separate Master file in the install bundle and preserve its runtime capability gate. Run `python scripts/check_protocol.py --fix` and then `python scripts/check_protocol.py` before you open a pull request; CI also smoke-tests that installation copies the Master.

## Principles to preserve

- **Evidence or it didn't happen.** Nothing may weaken the evidence rule.
- **Append-only pending list.** Nothing may let an agent edit another agent's rows.
- **Passive security.** Argos performs no exploitation, brute force, credential guessing or load testing. Proposals that add any of these will be declined.
- **No lock-in.** Agents and the Master stay plain Markdown that any AI can read. The Master may only claim orchestration when the runtime launches real independent agent calls; it stops with `NOT RUN` when that support is missing.
- **No personal data.** No names of real products, clients, paths, e-mail addresses or credentials in agents or examples. Use a fictional product.

## Pull requests

- One topic per pull request.
- Say what failure in a real audit prompted the change. A short example is enough.
- Expect questions about evidence: "how would an agent verify this?" is the usual review comment.
