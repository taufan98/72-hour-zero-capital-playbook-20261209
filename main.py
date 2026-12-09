#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — make.fun bounty entry.

Writes one short playbook to /output/entry.txt: a solo developer with $0
upfront capital and an AI coding assistant earns a first $500 in 72 hours,
paid on completion. Every step names the exact platform, the exact buyer
and their pain point, the exact deliverable, the exact price, and the exact
outreach script. Gate: UTF-8 text, 1 to 1000 characters.
"""

import os

ENTRY = (
    "72H, $0 TO $500 PLAYBOOK\n"
    "H0-4: Build a landing page with your AI assistant: headline, "
    "booking form, mobile layout.\n"
    "H4-8: Google Maps, search 'dentist [your city]'. Sites with no online "
    "booking: email the owner: 'Hi, I'm [Name]. Your site has no online "
    "booking, so patients must call. I build one for $200, live in 24h, pay "
    "only when it works. Reply YES and I start today.' Send 30.\n"
    "H8-32: First YES gets the page. $200 on delivery via Stripe link.\n"
    "H32-40: Upwork, 'WordPress fix', Payment verified. Buyer: small-business "
    "owner whose site shows a white screen. Deliverable: site back online in "
    "12h, $150. Proposal: 'Your site is down. I restore it in 12h for $150, "
    "paid on completion. I start now.'\n"
    "H40-56: Fix it, get $150.\n"
    "H56-64: Upwork, 'Figma to HTML'. Buyer: startup founder with a Figma "
    "file and no developer. Deliverable: one responsive page in 16h, $150. "
    "Proposal names their file.\n"
    "H64-72: Deliver, get $150. TOTAL: $200+$150+$150=$500 in 72h. Cost "
    "$0: free Upwork, free Gmail, free AI trial."
)


def main() -> None:
    # Guard the gate before writing anything.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
