<!--
  EXAMPLE ONLY. Pebble Bakery is a fictional product, and this is a shortened sample.
  A real report lists every checklist item of the agent. In a target repo it lives at
  audit/reports/YYYY-MM-DD_hephaestus.md
-->

# Components & States Auditor — Hephaestus · 2026-11-24

| | |
|---|---|
| **Target** | Pebble Bakery · `https://staging.pebblebakery.example` |
| **Commit** | `a1b2c3d` |
| **Scope** | Landing, pricing, cart drawer, checkout · logged out and customer account |
| **Input mode** | A (live browser) |
| **Map date** | 2026-11-24 |
| **Agent** | Hephaestus 1.0.0 |
| **Argos contract** | 1.0 |

## Top 3 problems

1. 🟠 **HEP-01**: primary and secondary buttons look identical on the pricing screen, so users cannot tell the recommended action.
2. 🟡 **HEP-02**: the cart drawer's close control is an icon with no accessible label or tooltip.
3. 🟡 **HEP-03**: the empty cart shows "Nothing here" and no way forward.

3 of 22 checks failed, 1 is unverified. Evidence quality is mostly `[Certain]`.

## Checklist

| ID | Status |
|---|---|
| HEP-C01 Button hierarchy | FAIL (→ HEP-01) |
| HEP-C02 Button labels | PASS |
| HEP-C03 Destructive actions | N/A (no destructive action exists in the audited scope) |
| HEP-C05 Touch and click targets | PASS |
| HEP-C06 Double-submit protection | UNVERIFIED (no test order allowed on this environment; hand off to Eris) |
| HEP-C15 Icons | FAIL (→ HEP-02) |
| HEP-C20 Empty states | FAIL (→ HEP-03) |
| … | *(the real report lists all 22)* |

## Findings

### HEP-01 · Primary and secondary buttons look identical on the pricing screen
- **Severity:** S1 · **Confidence:** [Certain] · **Effort:** S
- **Where:** /pricing · logged out · 375×812
- **Evidence:** `audit/map/screens/pricing__default__375.png`. "Start weekly box" and "Compare options" both use a filled blue background (`#2563EB`), 16 px bold text and the same height.
- **Why it matters:** the recommended action is not visually distinct, so first-time visitors have no cue about what to press first.
- **Fix:** keep "Start weekly box" filled and make "Compare options" an outlined secondary button.
- **Tracked as:** P-HEP-001

### HEP-02 · Cart drawer close button has no label
- **Severity:** S2 · **Confidence:** [Certain] · **Effort:** XS
- **Where:** cart drawer · any page · 1440×900
- **Evidence:** the close control is an "×" icon with no visible text, no tooltip and no `aria-label` (checked in the DOM).
- **Why it matters:** assistive technology announces it as "button", and mouse users get no confirmation of what it does.
- **Fix:** add `aria-label="Close cart"` and a tooltip.
- **Tracked as:** P-HEP-002

### HEP-03 · Empty cart has no next action
- **Severity:** S2 · **Confidence:** [Certain] · **Effort:** XS
- **Where:** cart drawer · empty · 375×812
- **Evidence:** `audit/map/screens/cart__empty__375.png` shows only the text "Nothing here".
- **Why it matters:** new users reach this state first and are left without a path to the product list.
- **Fix:** add a "Browse our loaves" button below the message.
- **Tracked as:** P-HEP-003

## Component × state matrix

| Component | Default | Hover | Focus | Disabled | Loading | Error | Empty | Success |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Primary button | ok | ok | ok | missing | missing | n/a | n/a | n/a |
| Secondary button | ok | ok | ok | missing | missing | n/a | n/a | n/a |
| Text input | ok | ok | ok | ok | n/a | ok | n/a | missing |
| Cart drawer | ok | n/a | broken | n/a | missing | missing | missing | ok |

## Delta since last report

First run. No previous report.

## What I could not verify

- Double-submit behaviour: no test order was permitted on staging. Handed to Eris.
- Behaviour in the business account: no credentials were provided for it.
- Focus order inside the cart drawer was checked by pointer only; Iris owns the keyboard path.

## Looks fine, but may hide problems

- All form fields have visible labels, but I only checked the English UI. The Portuguese labels may be longer and wrap badly (Daedalus).
- Button heights are consistent on the pages I sampled. The dashboard, which I did not reach, may differ.

## Handoffs

- Iris: focus is lost when the cart drawer opens (HEP-C12 touched it, but keyboard behaviour is hers).
- Harmonia: the "Compare options" label may conflict with the glossary term "Weekly box".

## Pending items added

P-HEP-001, P-HEP-002, P-HEP-003.
