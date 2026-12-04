---
name: ateliq-jewellery-pricing
description: Price a gold jewellery piece from today's gold rate the way an honest jeweller's bill does it - net weight x 24K rate x purity, plus making charges, stones and tax - using the Ateliq gold price (get_gold_price tool or GET https://ateliq.co/api/v1/gold-price). Use when someone asks what a gold chain, ring, bangle or necklace should cost, wants a jewellery bill checked, asks today's gold price per gram in USD, INR, GBP or AED, or asks how karat, purity stamps (999, 916, 750, 585) or making charges work.
license: MIT
metadata:
  homepage: https://ateliq.co/tools/gold-price-calculator/
  version: 1.0.0
---

# Jewellery pricing from the gold rate

## 1. Get the rate

- With the Ateliq MCP server connected: call `get_gold_price`.
- Otherwise: `GET https://ateliq.co/api/v1/gold-price` (no key). Read it at most every half hour.

The answer has `usd_per_troy_ounce`, `per_gram` for `24k`, `22k`, `18k` and `14k` in `USD`, `INR`, `GBP` and `AED`, the `exchange_rates_per_usd` used, and `as_of`.

**It is the international spot price**, not a shop's board rate: no import duty, no dealer margin, no local tax. A jeweller's 24K rate is usually higher. If the person has their jeweller's rate, use theirs and say so.

## 2. Do the sum

```
gold value     = net weight (g) x 24K rate per gram x purity
making charges = gold value x making %        (or a flat amount per gram, as the bill states)
subtotal       = gold value + making charges + stones and other charges
tax            = subtotal x tax rate           (India: GST 3% on gold and making; stones may be taxed separately)
price          = subtotal + tax
```

| Karat | Stamp | Purity |
| --- | --- | --- |
| 24K | 999 | 0.999 |
| 22K | 916 | 0.916 |
| 18K | 750 | 0.750 |
| 14K | 585 | 0.585 |
| 10K | 417 | 0.417 |
| 9K | 375 | 0.375 |

Use `per_gram["24k"]` x purity, or the matching `per_gram` karat value directly - they agree to rounding.

## 3. Show the bill line by line

Example: an 8 g 22K chain at a 24K rate of 10,000 INR/g, making 12%, no stones:

| Line | Amount |
| --- | --- |
| Gold: 8 g x 10,000 x 0.916 | 73,280 |
| Making charges at 12% | 8,794 |
| GST at 3% on gold and making | 2,462 |
| **Price** | **84,536 INR** |

Say the date and time of the rate (`as_of`), the currency, and that it is the international rate unless the person gave their own.

## Checking a bill

- The rate must match the purity stamp: 22K is priced at 91.6% of the 24K rate, never the full rate.
- Gold is charged on **net** weight; stones, beads and enamel are weighed out and priced on their own line.
- Making charges vary by design (often 8-25% in India); a very high percentage on a plain chain is worth questioning.
- Ask for a hallmark (in India, BIS HUID) on the piece and the bill.

## Do not

- Do not present the spot price as what a shop will charge.
- Do not give investment advice about gold; this is arithmetic for a purchase.

The interactive version is the free calculator at https://ateliq.co/tools/gold-price-calculator/. Jewellers who want this priced live on the shop floor can look at the Ateliq Counter: https://ateliq.co/product/counter/
