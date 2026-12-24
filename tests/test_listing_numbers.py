"""Check that the numbers on the page agree with each other.

Every figure on this page comes from Egypt Best Properties' own listing, which
this repo cannot fetch and does not control. So the check here is not "is the
price right" (only the office can say that). It is the one thing that can be
checked: the page states a price, an area and a price per metre, and it says
the price per metre is computed from the other two. This proves the page's own
arithmetic and its own two copies of the price agree.

Run from the repository root:  python tests/test_listing_numbers.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
README = ROOT / "README.md"

FAILS = []


def check(name, got, want):
    ok = got == want
    print(("ok   " if ok else "FAIL ") + name + f": got {got!r}, want {want!r}")
    if not ok:
        FAILS.append(name)


def main():
    page = PAGE.read_text(encoding="utf-8")

    # 1. The three numbers the page states, as written.
    check("price on the page", page.count("28,219,000"), 3)
    check("area on the page", page.count("156 م²") >= 1, True)
    check("price per metre on the page", page.count("180,891"), 1)

    # 2. The structured data carries the same price as the visible text.
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
    check("structured data block", len(blocks), 1)
    offer_price = None
    if blocks:
        offer_price = json.loads(blocks[0])["offers"]["price"]
    check("structured price", offer_price, 28219000)
    check("structured price equals the visible price",
          f"{offer_price:,}" == "28,219,000", True)

    # 3. The arithmetic the page claims to have done.
    computed = round(28219000 / 156)
    check("price per metre is price over area", computed, 180891)
    check("the page's price per metre is that number", f"{computed:,}" in page, True)
    check("the page says the price per metre is computed, not quoted",
          "محسوب من السعر والمساحة" in page, True)

    # 4. The page keeps the two things that make it honest.
    check("page says the data is from the office's listing", "صفحة المكتب" in page, True)
    readme = README.read_text(encoding="utf-8")
    check("README says it is not affiliated",
          "It is not affiliated with Egypt Best Properties" in readme, True)
    check("README says the enquiry reaches the office on WhatsApp",
          "opens the office's own WhatsApp" in readme and "The buyer presses send" in readme, True)
    check("page tells the buyer the message opens in WhatsApp and they press send",
          "وانت بتدوس إرسال" in page, True)

    print()
    if FAILS:
        print(f"{len(FAILS)} check(s) failed: {', '.join(FAILS)}")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
