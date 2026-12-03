# Changelog

## Argos 1.1.0 · 2026-12-03

Adds a real Master orchestration contract with a runtime capability gate, batches of at most four independently launched specialists, report validation and targeted retries. Serializes shared pending-list updates to prevent parallel write loss. The installer now includes the Master instructions; checks cover the package and the CI workflow smoke-tests installation.

| Agent | Version | Change |
|---|---|---|
| Anaximander | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Hephaestus | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Daedalus | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Harmonia | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Theseus | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Iris | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Atalanta | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Eris | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Cerberus | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Peitho | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Metis | 1.1.0 | Deeper scope inventory, evidence and completion checks |
| Mnemosyne | 1.1.0 | Deeper scope inventory, evidence and completion checks |


All notable changes to Argos. Releases are tagged `vX.Y.Z`. Every agent also carries its own version: shown in its file, in the header of every report it writes and in the `Agent` column of `PENDING.md`, so you can always tell which version of an agent produced what, and when.

Version rules are in [`CONTRACT.md`](CONTRACT.md) (section 12). Each agent version below must match the `Version` row at the top of its file; `scripts/check_protocol.py` enforces it.

## Argos 1.0.0 · 2026-11-29

First tagged release. Contract 1.0.

| Agent | Version | Change |
|---|---|---|
| Anaximander | 1.0.0 | Initial release |
| Hephaestus | 1.0.0 | Initial release |
| Daedalus | 1.0.0 | Initial release |
| Harmonia | 1.0.0 | Initial release |
| Theseus | 1.0.0 | Initial release |
| Iris | 1.0.0 | Initial release |
| Atalanta | 1.0.0 | Initial release |
| Eris | 1.0.0 | Initial release |
| Cerberus | 1.0.0 | Initial release |
| Peitho | 1.0.0 | Initial release |
| Metis | 1.0.0 | Initial release |
| Mnemosyne | 1.0.0 | Initial release |
