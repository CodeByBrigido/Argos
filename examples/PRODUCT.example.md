<!--
  EXAMPLE ONLY. Pebble Bakery is a fictional product.
  Copy this file to the ROOT of the repo you want audited, rename it PRODUCT.md and fill it in.
  Never put credentials, tokens or personal data in this file.
-->

# Pebble Bakery · PRODUCT.md

**Last reviewed:** 2026-11-20

## 1 · Product

- **Name:** Pebble Bakery
- **Promise (one line):** Fresh sourdough delivered to your door every Saturday, with no commitment.
- **Status:** Live, in beta for deliveries within one city.

## 2 · Audience and personas

| Persona | Who they are | Main goal |
|---|---|---|
| **Maya** | Busy parent, shops on her phone, cares about price and reliability | Order a weekly loaf in under three minutes |
| **Tom** | Food enthusiast, reads ingredients and sourcing | Check what is in the bread and where it comes from |
| **Ines** | Office manager ordering for a team | Set up a recurring order and receive a proper invoice |

## 3 · Environments

| Environment | URL | Owned or authorised for audit |
|---|---|---|
| Production | `https://www.pebblebakery.example` | Yes, read-only audit; create at most one test order, then cancel it |
| Staging | `https://staging.pebblebakery.example` | Yes, full audit |

**Test accounts:** the owner provides one customer account and one business account at run time. They are never stored in the repo.

## 4 · Ideal journeys

1. **First order (Maya):** landing → see price and delivery day → choose a loaf → sign up or continue as guest → pay → confirmation. Target: at most 6 steps.
2. **Check ingredients (Tom):** landing → product page → ingredients and sourcing visible without signing in.
3. **Recurring team order (Ines):** sign up as business → set weekly quantity → add invoice details → confirm.
4. **Cancel (all):** account → subscription → cancel in at most 3 clicks, no e-mail required.

## 5 · Tone and voice

Warm, plain and a little playful. Short sentences. No jargon, no exclamation marks in error messages. Speak to the customer as "you"; refer to ourselves as "we".

## 6 · Languages

- **UI languages:** English (default), Portuguese
- **Report language:** English

## 7 · Glossary

| Use | Do not use |
|---|---|
| **Weekly box** | Subscription, plan, package |
| **Saturday delivery** | Weekend delivery |
| **Loaf** | Item, unit |
| **Pause** | Freeze, suspend |

## 8 · Pricing and plans (as the product states them)

- Sourdough loaf: €6.50, delivered Saturday, free delivery over €25.
- Weekly box of 3 loaves: €18, cancel any time.
- Prices include VAT.

## 9 · Accessibility target

WCAG 2.2 AA.

## 10 · Jurisdictions and data collected

- **Customers in:** the EU (GDPR applies).
- **Data collected:** name, e-mail, delivery address, order history, payment handled by a third-party processor (no card data stored by us).

## 11 · Out of scope

- No delivery outside the launch city for now.
- No mobile app; the website is the product.
- No gift cards in this version.
