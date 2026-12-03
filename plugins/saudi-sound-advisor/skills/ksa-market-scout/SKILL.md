---
name: ksa-market-scout
description: Finds live prices, availability and warranty for audio products in Saudi Arabia using web search in the current conversation, never from memory. Use for any question about where to buy, how much a soundbar, speakers, receiver or PA system costs in Saudi, whether something is available locally, deals, or whether to buy now or wait for a sale. Arabic triggers include كم سعر، وين القاه، متوفر بالسعودية، عروض، الجمعة البيضاء، ارخص مكان، ضمان الوكيل.
---

# KSA Market Scout

Build a short, dated, verifiable shortlist from live Saudi sources. Nothing from memory: model names you know are only search leads until a current Saudi listing confirms them.

## Inputs

The Brief and the system families plus search minimums from venue-acoustics. If missing, ask for budget and system type in one line or infer them from the conversation.

## Procedure

1. **Discover current models.** For each family, search for current generation models (this year and last year) with independent reviews. Look for successor models: a newer model may have replaced the one you know.
2. **Find Saudi prices.** For each candidate (max 6), search Saudi stores from `references/ksa-stores.md`. Try at least 2 stores per finalist. Open the product page with a fetch when possible; search snippets can be stale.
3. **Record every price** in the table format below. Use the exact model number including region suffix when shown.
4. **Check warranty and availability**: local agent warranty vs import, in stock or not, delivery.
5. **Timing call**: use `references/sale-calendar.md` to say buy now or wait, with the reason. Label it as an expectation, not a fact.
6. **Budget fit**: put the full system cost (bar + sub + rears, or receiver + speakers + cables + stands + installation estimate). Mark anything that only fits with a coupon.

## Evidence rules

* No price without URL and date checked (today's date).
* If the page shows a different price than search, use the page and note it.
* If two stores disagree, show both.
* If a price can't be confirmed on a Saudi page, write "السعر غير مؤكد" and never use it to rank first.
* Price older than 30 days or from a cached snippet: tag "قديم".
* Imports (Amazon global, Noon global, grey market): tag "بدون ضمان وكيل" when warranty is not local.
* If store pages block reading, say which store failed and continue with others. Never fill gaps by estimation.

## Output format

```
| الجهاز | النوع | السعر | المتجر | الضمان | التوفر | تاريخ التحقق |
|---|---|---|---|---|---|---|
| Model (exact) | soundbar 7.1.3 | 2,299 ر.س | [store](url) | وكيل | متوفر | 2026-12-03 |
```

Then 1 line: buy now or wait, and why.
