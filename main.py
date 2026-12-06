#!/usr/bin/env python3
"""One-line entry: a one-sentence moon restaurant review.

Candidates considered (five different premises):
1. "Five stars for the Earthrise view and freeze-dried tiramisu, one
   star for paying $412 to chew in a helmet while my soup floated
   past the waiter — book the window, skip the soup."
   (split-verdict + bill + recommendation premise)
2. "The tasting menu was superb, but at one-sixth gravity my
   soufflé rose, kept rising, and is now technically in orbit."
   (low-gravity dish premise)
3. "Romantic Earthlight, attentive staff, and a wine list priced
   like it was shipped from Earth — because it was, at $900 a
   bottle." (import-cost premise)
4. "Booked for the view, stayed because the airlock queue was 40
   minutes; the dehydrated duck almost made the wait worth it."
   (airlock-queue premise)
5. "No atmosphere, literally or otherwise: silent room, grey
   everything, and the best mashed potato I have eaten off a
   Velcro tray." (no-atmosphere pun premise)

Chosen: candidate 1. It is unmistakably a just-ate-it moon review:
a verdict (five stars / one star), a complaint (chewing in a helmet,
runaway soup), a bill ($412), ambience (Earthrise view) and a
recommendation (book the window, skip the soup) in one sentence.
"""

import os

ENTRY = (
    "Five stars for the Earthrise view and freeze-dried tiramisu, one "
    "star for paying $412 to chew in a helmet while my soup floated "
    "past the waiter — book the window, skip the soup."
)
MAX_CHARS = 240


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {MAX_CHARS}) -> {path}")


if __name__ == "__main__":
    main()
