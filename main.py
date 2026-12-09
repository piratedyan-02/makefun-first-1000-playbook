#!/usr/bin/env python3
"""Write one text to /output/entry.txt.

Entry for the make.fun bounty "The First $1,000 Playbook"
($2 (8 paid places, 1st $0.64), https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. Judge brief: one short text, at most 900 characters, spelling out how someone makes $1,000 in the first week with an AI agent: the specific work the agent does, who pays for it, what it costs to start, and how the money actually lands inside seven days; judged on how realistically a newcomer could follow it from a standing start.
"""

import os
from pathlib import Path

LINE = (
    'Day 1: pick one boring, billable job an AI agent does well — turning messy PDFs and scans into clean spreadsheets. Day 2: list it on Fiverr and Upwork at $25 a batch, with three before-and-after samples made from public documents. Day 3: message 30 small accountants, lawyers and clinic admins offering the first batch free if they pay $150 for the next five. Days 4–6: the agent converts files while you QA each sheet — two clients at $150–$250 each covers the week. Cost to start: $0, free tiers only. Money lands by PayPal or bank transfer on delivery, day 7 at the latest — $1,000 is four clients, not a miracle.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
