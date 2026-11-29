<!--
  EXAMPLE ONLY. Pebble Bakery is a fictional product.
  In a real target repo this file lives at audit/PENDING.md.

  Rules (full text in CONTRACT.md §8):
  - APPEND-ONLY. Add rows at the end. Never edit, reorder or delete a row.
  - ID = P-<AGENT CODE>-<NNN>, counted per agent, so parallel runs never collide.
  - Agent column = <name>@<agent version>, so you can see which version of an agent wrote the row.
  - A status change is a NEW row with the same ID. The LAST row of an ID is its current status.
  - Max 10 new rows per agent per run. Check for an open duplicate before adding.
-->

# Pending items · Pebble Bakery

| ID | Status | Date | Sev | Effort | Agent | Title | Where | Ref |
|---|---|---|---|---|---|---|---|---|
| P-ANX-001 | OPEN | 2026-11-24 | S1 | S | anaximander@1.0.0 | Ingredients page is not linked from any menu or product page | /ingredients | reports/2026-11-24_anaximander.md#ANX-02 |
| P-HEP-001 | OPEN | 2026-11-24 | S1 | S | hephaestus@1.0.0 | Primary and secondary buttons look identical on the pricing screen | /pricing · 375×812 | reports/2026-11-24_hephaestus.md#HEP-01 |
| P-HEP-002 | OPEN | 2026-11-24 | S2 | XS | hephaestus@1.0.0 | Icon-only close button on the cart drawer has no label | cart drawer | reports/2026-11-24_hephaestus.md#HEP-02 |
| P-HEP-003 | OPEN | 2026-11-24 | S2 | XS | hephaestus@1.0.0 | Empty cart shows no next action | cart drawer · empty | reports/2026-11-24_hephaestus.md#HEP-03 |
| P-DAE-001 | OPEN | 2026-11-24 | S2 | S | daedalus@1.0.0 | Body text is centred on three inner pages | /about, /delivery, /faq | reports/2026-11-24_daedalus.md#DAE-01 |
| P-HAR-001 | OPEN | 2026-11-24 | S0 | XS | harmonia@1.0.0 | Checkout total differs from the advertised price of the weekly box | /pricing vs /checkout | reports/2026-11-24_harmonia.md#HAR-01 |
| P-HAR-002 | OPEN | 2026-11-24 | S2 | S | harmonia@1.0.0 | "Subscription" used instead of the glossary term "Weekly box" | dashboard, e-mails | reports/2026-11-24_harmonia.md#HAR-05 |
| P-THE-001 | OPEN | 2026-11-24 | S1 | M | theseus@1.0.0 | Cancelling needs an e-mail to support; joining takes one click | /account | reports/2026-11-24_theseus.md#THE-03 |
| P-ERI-001 | OPEN | 2026-11-24 | S1 | M | eris@1.0.0 | Double-clicking "Pay" can create two orders | /checkout | reports/2026-11-24_eris.md#ERI-02 |
| P-CER-001 | OPEN | 2026-11-24 | S1 | S | cerberus@1.0.0 | Security header gap on main site | www | audit/private/2026-11-24_cerberus.md |
| P-IRI-001 | OPEN | 2026-11-24 | S1 | S | iris@1.0.0 | Body text contrast below 4.5:1 on the hero section | / · 1440×900 | reports/2026-11-24_iris.md#IRI-02 |
| P-PEI-001 | OPEN | 2026-11-24 | S1 | S | peitho@1.0.0 | The recommended pricing option is not visually distinguished | /pricing · 375×812 | reports/2026-11-24_peitho.md#PEI-03 |
| P-MET-001 | OPEN | 2026-11-24 | - | M | metis@1.0.0 | [IDEA] Show a "next Saturday" delivery countdown on the first screen | / | reports/2026-11-24_metis.md#MET-02 |
| P-PEI-001 | DUPLICATE | 2026-11-25 | - | - | mnemosyne@1.0.0 | Same problem as P-HEP-001, reported from the trust angle | /pricing | P-HEP-001 |
| P-HAR-001 | RESOLVED | 2026-12-02 | - | - | mnemosyne@1.0.0 | Price now matches at checkout; verified in the next Harmonia run | /pricing vs /checkout | reports/2026-12-02_harmonia.md#delta |
| P-ERI-001 | REOPENED | 2026-12-09 | S1 | M | eris@1.0.0 | Double-click on "Pay" still creates two orders on slow connections | /checkout | reports/2026-12-09_eris.md#ERI-01 |
