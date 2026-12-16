"""The funniest one-line text from your cat at 3 A.M.

Tournament notes: 18 candidates across different angles (empty-bowl
alarm, door indecision, vomit on the good rug, performance review,
face-sit breathing check, moth hostage, gravity test, red dot,
toy-mouse tribute, laundry claim, corner ghost, alarm negotiation,
tap obedience, neighbor-cat security, keyboard email, kitchen
decision, hallway zoomies, box versus bed) were compared pairwise
on specificity, surprise, and fit to the prompt. The empty-bowl
escalation won: a concrete visual detail (one bare corner of the
bowl) plus a deadpan threat to escalate the complaint through the
house beats the truer-but-plainer kitchen-decision line and the
proud toy-mouse tribute on payoff and originality.

Revision log:
- v1: first draft of the winning line, capitalised and wordy.
- v2: lowercase texting voice; swapped the flat "emergency" ending
  for an escalation threat (hallway, then stairs) as the payoff.
- v3: tightened to staccato sentences, one texting beat each, so
  the stairs threat lands as a clean final beat (109 chars).
"""

LINE = (
    "wake up. i can see the bottom of my bowl in one corner. "
    "i've told the hallway. don't make me tell the stairs."
)

assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
