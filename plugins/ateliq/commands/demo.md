---
description: Request an Ateliq demo for yourself or your brand
argument-hint: "[name, work email, brand]"
---

Request an Ateliq demo for the person you are working with. Details given: `$ARGUMENTS`

1. You need their full name, work email (not a free mailbox such as gmail.com) and brand. Optional: what the brand sells (Jewellery, Fashion or Both), how many stores, and a message. Ask for anything missing. Stop until you have it.
2. Show the details back and ask the person to confirm they want the request sent. Stop until they say yes.
3. Call `request_ateliq_demo` with the details and a new `idempotency_key` (a UUID).
4. Tell them the request id, that a person from Ateliq replies by email within two working days, and that they can book a 30-minute slot now at https://cal.id/nagent/product-walkthrough?duration=30.

If a field is refused, show the message and ask the person to fix it. Never send a request the person has not confirmed.
