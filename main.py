"""One line about deploying on a Friday, and why this image earns it.

Friday deploys have a special cruelty: the work is technically finished,
yet nobody sane believes the evening is actually theirs. A green build
should feel like permission to relax, but experienced engineers hear it
as a starting pistol that has not quite fired yet.

That tension is why the entry ends on an unopened beer going back into
the fridge. The drink was already imagined, maybe already held, and
returning it says more than a speech about pager duty ever could. It is
a tiny, private ceremony of postponed celebration.

I deliberately avoided the stock version where someone spends all
weekend hunched over a laptop, because that outcome is so familiar it
barely registers. The quieter beat lands earlier: nothing has broken,
nobody has called, and still the engineer refuses to trust the calm.
The word "quietly" does the heavy lifting: no rant, no slammed door,
just resignation performed at refrigerator volume, door clicking shut.
"""

import os

# Angles I discarded while trimming this down:
# - A production outage at midnight: dramatic, but it lets the deploy
#   itself off the hook by turning dread into a confirmed disaster.
# - Blaming a manager who demanded the release: easy target, and it
#   makes the joke about office politics instead of superstition.
# - Counting down to Monday standup: accurate, yet too explanatory
#   for a line that works better as a single observed gesture.

ENTRY = (
    "Friday deploy went green, so the on-call engineer quietly put their unopened beer back in the fridge."
)


def check_entry(text: str) -> None:
    """Fail loudly if the entry ever breaks the contest constraints."""
    assert text.strip(), "entry must not be blank or only whitespace"
    assert len(text) <= 140, f"entry is {len(text)} chars; limit is 140"
    assert "\n" not in text, "entry must stay on a single line"
    assert "\r" not in text, "entry must not contain carriage returns"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
