<!--
  EXAMPLE ONLY. Pebble Bakery is a fictional product.
  In a real target repo this file lives at audit/PRIORITIES.md.
  It is REGENERATED from scratch by Mnemosyne at the end of every round. Do not edit it by hand.
-->

# Priorities · Pebble Bakery

**Generated:** 2026-11-25 · **Commit:** `a1b2c3d` · **Argos contract:** 1.0

| 🔴 S0 | 🟠 S1 | 🟡 S2 | 🔵 S3 | 💡 Ideas |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 6 | 4 | 0 | 1 |

> **Start here:** P-HAR-001. The checkout total differs from the advertised price. It is a blocker and a one-line fix.

## 🚨 Now

| ID | Sev | Effort | Score | Title | Where | Agent |
|---|:---:|:---:|:---:|---|---|---|
| P-HAR-001 | 🔴 S0 | XS | 8.0 | Checkout total differs from the advertised price of the weekly box | /pricing vs /checkout | Harmonia |
| P-HEP-002 | 🟡 S2 | XS | 2.0 | Icon-only close button on the cart drawer has no label | cart drawer | Hephaestus |
| P-HEP-003 | 🟡 S2 | XS | 2.0 | Empty cart shows no next action | cart drawer · empty | Hephaestus |
| P-HEP-001 | 🟠 S1 | S | 2.0 | Primary and secondary buttons look identical on the pricing screen | /pricing · 375×812 | Hephaestus |
| P-IRI-001 | 🟠 S1 | S | 2.0 | Body text contrast below 4.5:1 on the hero section | / · 1440×900 | Iris |
| P-ANX-001 | 🟠 S1 | S | 2.0 | Ingredients page is not linked from any menu or product page | /ingredients | Anaximander |

## ⏭️ Next

| ID | Sev | Effort | Score | Title | Where | Agent |
|---|:---:|:---:|:---:|---|---|---|
| P-ERI-001 | 🟠 S1 | M | 1.3 | Double-clicking "Pay" can create two orders | /checkout | Eris |
| P-THE-001 | 🟠 S1 | M | 1.3 | Cancelling needs an e-mail to support; joining takes one click | /account | Theseus |
| P-DAE-001 | 🟡 S2 | S | 1.0 | Body text is centred on three inner pages | /about, /delivery, /faq | Daedalus |
| P-HAR-002 | 🟡 S2 | S | 1.0 | "Subscription" used instead of the glossary term "Weekly box" | dashboard, e-mails | Harmonia |

## 🗂️ Later

Nothing open with a score below 1.

## 🔒 Private findings

Details are in `audit/private/` and are not shown here.

| ID | Sev | Effort | Agent |
|---|:---:|:---:|---|
| P-CER-001 | 🟠 S1 | S | Cerberus |

## 💡 Ideas

| ID | Impact | Title |
|---|---|---|
| P-MET-001 | High | Show a "next Saturday" delivery countdown on the first screen |

## ⚔️ Contradictions

| Claim A | Claim B | Reports | What would settle it |
|---|---|---|---|
| "Free delivery over €25" (Harmonia, pricing page) | "Free delivery over €30" (Peitho, checkout screenshot) | HAR-03 · PEI-06 | Check the delivery rules configured in the shop settings |

## 🧭 Coverage

| Agent | Version used | Last report | Age | Status |
|---|:---:|---|---|---|
| Anaximander | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Hephaestus | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Daedalus | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Harmonia | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Theseus | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Iris | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Atalanta | 0.9.0 | 2026-09-30 | 56 days | 🟡 🔄 |
| Eris | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Cerberus | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Peitho | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Metis | 1.0.0 | 2026-11-24 | 1 day | 🟢 |
| Mnemosyne | 1.0.0 | 2026-11-25 | today | 🟢 |

## 🧑‍⚖️ Decisions needed from the owner

1. Which free-delivery threshold is correct (see Contradictions)?
2. Atalanta's last report is 56 days old and was written by version 0.9.0; version 1.0.0 is installed (🔄). Re-run it before the next release?

---

*Score = severity weight ÷ effort weight (S0 = 8, S1 = 4, S2 = 2, S3 = 1; XS = 1, S = 2, M = 3, L = 5).*
