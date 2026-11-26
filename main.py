"""One-star review of something essential.

Writes a single deadpan one-star review (<=160 chars) of an everyday
essential to /output/entry.txt, as required by the make.fun bounty
"One-Star Review of Something Essential" (program/v1 harness).

The review was picked from the candidates below against the judge's
brief: a real one-star review of an everyday essential, the sharpest
true grievance, deadpan throughout, a turn in the last few words,
tight and specific, one joke only.

Scored against that brief, the gravity line wins: the grievance is
universal (everyone has dropped a phone face-down), the deadpan holds
(no winking, no exclamation mark), and the sting lands in a single
final word, "Priorities.", after the complaint has been read straight.
Runner-up was the sleep line ("a 3 a.m. meeting with my own
thoughts"); the oxygen and water lines score well on grievance but
end flat, with no turn in the last few words.
"""

import os

# Candidates considered (all <= 160 chars, single line, deadpan).
CANDIDATES = [
    "Gravity: holds the oceans in place but cannot keep my phone off "
    "the concrete. Priorities. One star.",
    "Wi-Fi: full bars in the bathroom, none at my desk. It knows "
    "exactly where I need it. One star.",
    "Sleep: I give it eight hours and wake up tired, sore, and wide "
    "awake at 3 a.m. for no reason. One star.",
    "Oxygen: free and everywhere, yet I still run out of it climbing "
    "a single flight of stairs. One star.",
    "Water: tasteless, odourless, and somehow the only thing standing "
    "between me and a headache. Doing the bare minimum. One star.",
    "Mondays: turn up every week on time, contribute nothing, and "
    "somehow make Friday feel further away. One star.",
    "The sun: rises every morning without fail, then spends the day "
    "bleaching my furniture and ruining my sleep. One star.",
    "Sleep: eight hours in, still tired, plus a sore neck and a 3 a.m. "
    "meeting with my own thoughts. One star.",
    "Gravity: keeps everything down, including my toast, my phone, "
    "and my weekend plans. One star.",
    "Water: falls from the sky for free, yet somehow costs four "
    "dollars in a bottle at the airport. One star.",
]

# Winner: gravity. The grievance (a dropped phone on concrete) is the
# small daily annoyance everyone recognises; "Priorities." turns in
# the last word after the complaint has been read straight.
REVIEW = CANDIDATES[0]


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 160, f"review is {len(text)} chars"
    assert "\n" not in text, "review must be a single line"
    assert text.endswith("One star."), "review must end as a one-star review"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
