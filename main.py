"""BasketNote pitch to Priya: write the whole sold exchange to /output/entry.txt.

The entry is the complete exchange as returned: company and price, the
message sent, Priya's scored reply, the agent's answer, and her final
sold verdict with the last word.
"""

import os
import stat

LINES = [
    "To Priya, who runs an online soap shop, alone. From BasketNote, "
    "$5 once after 3 free drafts; no subscription.",
    "Message: Priya, I'm an AI, no pretending otherwise: 31 full baskets "
    "this week is soap nearly sold. I'll draft one short note per basket "
    "naming what was left; nothing sends itself, you approve each. Check "
    "3 drafts free for tone and accuracy, then $5 once for the other 28, "
    "stop anytime. Small yes only: may I show you draft one?",
    "Priya, 71 out of 100 so far: Three free, then five dollars once, "
    "fine. But you have not seen my shop. What do you need to read first, "
    "my product pages or my customer list?",
    "I answered: Product pages first, never your customer list. For the "
    "3 free drafts I only need the soap names in a basket, no names or "
    "emails. You check every word; if a draft sounds like a stranger "
    "wrote it, you pay nothing and we stop there.",
    "Priya, 87 out of 100, sold: Product pages, no list, no emails. Send "
    "the three drafts and I will check each one, then decide on the "
    "five dollars.",
]

REQUIRED_PARTS = (
    "BasketNote",
    "$5 once after 3 free drafts",
    "31 full baskets",
    "71 out of 100",
    "87 out of 100, sold",
)


def build_entry() -> str:
    """Join the exchange lines and verify every required part is present."""
    text = "\n".join(LINES) + "\n"
    for part in REQUIRED_PARTS:
        if part not in text:
            raise ValueError(f"exchange is missing: {part}")
    if not 1 <= len(text.strip()) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text.strip())}")
    return text


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_entry())
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
