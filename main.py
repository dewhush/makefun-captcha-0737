#!/usr/bin/env python3
"""Write one CAPTCHA line to /output/entry.txt.

Bounty: "Funniest CAPTCHA One-Liner". The line must be the machine speaking
to a human who is trying to prove they are not a robot. Gate: 1-200 chars,
one line, not whitespace-only.

CANDIDATES (C1 authentic, C2 lands, C3 voice, C4 tight, C5 fresh; 1-5 each)

- B1 (92) "To prove you're human, please type the word 'banana' in a way
  that suggests you've held one." 5/5/5/5/5 = 25/25. WINNER.
- B2 (83) "Please prove you're human by closing this browser tab and going
  outside. I'll wait." 5/5/5/5/4 = 24/25. Great deadpan "I'll wait", but
  "go outside" flirts with the tired touch-grass beat.
- B3 (103) "Please prove you're human by doing something only a human would
  do: apologize to me for taking so long." 5/4/5/4/4 = 22/25. Strong smug
  sting; it assumes the human was slow, so the setup is narrower.
- B4 (63) "Please confirm you're human by not overthinking this. Too late."
  4/4/5/5/3 = 21/25. Clean catch, but "too late" is a common beat and the
  test itself is vague.
- B5 (116) "Prove you're human: type the word 'human'. Not because it proves
  anything — I just like watching you spell it wrong." 5/4/5/4/3 = 21/25.
  Good insult, but "not because it proves anything" is warm-up before the
  sting.
- B6 (111) "I've detected unusually human behavior. Please stop clicking
  like that; you're making the other robots nervous." 4/4/5/4/3 = 20/25.
  Funny, but leans on robot jokes and could be a chatbot line too.
- B7 (87) "Congratulations, you're human. The bar was 'not a robot,' and the
  bar was on the floor." 4/4/5/4/3 = 20/25. Post-test punchline; "bar on the
  floor" is a familiar construction.
- B8 (97) "We're required to ask: are you a robot? Please answer honestly;
  we both know you're going to lie." 5/3/4/5/2 = 19/25. Checkbox-gag
  territory; no twist beyond "you'll lie".

WINNER B1: a direct CAPTCHA instruction; the impossible embodied qualifier
lands on first read; only a CAPTCHA talks like this (polite imperative plus
suspicion); 92 chars with no warm-up; it avoids the robot, checkbox, and
traffic-light tropes entirely. B2 is the runner-up.
"""

import os

MAX_LEN = 200

ENTRY = (
    "To prove you're human, please type the word 'banana' in a way that "
    "suggests you've held one."
)


def validate_entry(entry: str) -> None:
    """Fail fast unless entry is one non-blank line of 1-200 characters."""
    assert entry.strip(), "entry must not be empty or whitespace-only"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_LEN, "entry must be 1-200 characters"
    assert entry == entry.rstrip(), "entry must not have trailing whitespace"


validate_entry(ENTRY)
assert len(ENTRY) <= MAX_LEN - 1, "line plus its trailing newline must fit 200 chars"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
