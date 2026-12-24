# Egypt Best, unit 26: a demo page

[![checks](https://github.com/mohamed-oda245/egyptbest-unit-26/actions/workflows/checks.yml/badge.svg)](https://github.com/mohamed-oda245/egyptbest-unit-26/actions/workflows/checks.yml)

A single page that presents one real listing from Egypt Best Properties' own website, with a small
assistant that answers questions about it. Arabic, right to left.

**Live:** https://mohamed-oda245.github.io/egyptbest-unit-26/

## What this is, and what it is not

This is a demo built by the5vs from the office's published listing for one unit, read on 21 December
2026. It is not affiliated with Egypt Best Properties, it is not their page, and it makes no claim that
we have done work for them.

Every number on the page comes from the office's own listing page: the 156 m², the four bedrooms, the
three bathrooms, the 28,219,000 EGP price, the developer, the compound and the location. The one number
that is computed is the price per metre, 180,891 EGP, and the page says on its face that it is computed
from the price and the area.

Where the office published nothing, the page says so and asks the buyer instead of inventing an answer:
floor and finishing, handover date, payment plan, and viewing. It also repeats the office's own title for
the unit even where it disagrees with the compound data, and says that it is doing so.

## What it does not do

- It does not book, reserve, price anything new, or take a payment. The form at the bottom writes the
  enquiry out and opens the office's own WhatsApp on the published number, with the buyer's name, number,
  question and preferred viewing time in the message. The buyer presses send; the message then arrives in
  the office's WhatsApp, where a person reads it.
- It stores nothing on a server and sends nothing by itself; the record in the page stays in the browser it
  was typed in.
- It is not connected to Egypt Best's site, CRM or listings.
- There is no automated check of the figures themselves, because only the office can confirm its own
  listing. What is checked on every push is that the page agrees with itself: `tests/test_listing_numbers.py`
  (12 checks) proves the price per metre is the price over the area, that the structured data carries the
  same price as the visible text, and that the page still says the price per metre is computed.

A demo by the5vs.
