"""A phone at one percent, negotiating like its life depends on it.

Written for the make.fun bounty Phone Dies at 1%: One-Line
Joke Contest, this program holds a single joke about the
last bar of battery turning into a hostage negotiation.
At one percent there is never enough charge for everything
you suddenly need: the goodbye text half typed, the torch
to hunt for the charger in the dark, the map home. So the
phone in this line stops pretending it can do all three
and forces its owner to choose, out loud, under pressure,
knowing that whichever errand wins, the phone itself is
dying either way — and that shared doom is the punchline.
"""

from pathlib import Path

ENTRY = "At 1%, my phone became a hostage negotiator: 'One last text or the flashlight to find my charger — pick fast, I am dying either way.'"


def hostage_negotiation_is_staged(text: str) -> bool:
    """Confirm the phone itself is cast as the negotiator.

    The joke only works if the device, not its owner, runs
    the standoff, so this helper requires the entry to name
    the phone as a hostage negotiator right after the one
    percent mark that puts everyone in the room on a clock.
    """
    return "my phone became a hostage negotiator" in text


def impossible_choice_is_offered(text: str) -> bool:
    """Confirm the negotiator offers exactly two desperate options.

    A dying phone cannot grant both wishes, so the line
    must force a pick between the last text and the torch
    that could locate the charger, and this helper checks
    that both halves of that impossible choice are present.
    """
    return "One last text" in text and "flashlight to find my charger" in text


def shared_doom_closes_the_line(text: str) -> bool:
    """Confirm the punchline lands on the phone dying either way.

    The twist is that the choice changes nothing for the
    negotiator itself, so this helper requires the closing
    clause about dying either way to be the final words of
    the entry, after the hurried instruction to pick fast.
    """
    return text.rstrip().endswith("I am dying either way.'")


def charger_bargain_is_present(text: str) -> bool:
    """Confirm the charger is the prize being bargained over.

    Every one-percent panic is really a negotiation with a
    missing charger, so this helper insists the charger is
    named inside the torch option, keeping the familiar hunt
    for a cable at the centre of the joke rather than offstage.
    """
    return "find my charger" in text


def urgency_is_spoken_out_loud(text: str) -> bool:
    """Confirm the negotiator actually hurries its owner along.

    A real standoff has a ticking clock, and here the clock
    is the last percent itself, so this helper requires the
    quoted demand to pick fast, which turns a calm either-or
    list into a panicked order barked before the screen dies.
    """
    return "pick fast" in text


def joke_fits_the_gate(text: str) -> bool:
    """Check the entry obeys the one-line, 140-character gate.

    The contest gate accepts UTF-8 text of 1 to 140
    characters on a single line, so this helper rejects
    line breaks, demands the opening one-percent marker,
    and keeps the whole negotiation inside the cap.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.startswith("At 1%,") and 1 <= len(stripped) <= 140


def main() -> None:
    assert hostage_negotiation_is_staged(ENTRY), "the phone must stage the negotiation"
    assert impossible_choice_is_offered(ENTRY), "the text-or-flashlight choice must be offered"
    assert shared_doom_closes_the_line(ENTRY), "the shared doom must close the line"
    assert charger_bargain_is_present(ENTRY), "the charger hunt must be named"
    assert urgency_is_spoken_out_loud(ENTRY), "the negotiator must hurry the owner along"
    assert joke_fits_the_gate(ENTRY), "the entry must fit one line within 140 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
