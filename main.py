"""A cold-email subject line you can refill like a coffee cup.

Written for the make.fun bounty The Cold-Email Subject Line
Formula, this program holds one reusable fill-in formula plus
one filled example, kept together under forty words. The
formula names the recipient, points at one specific thing they
own, promises a concrete amount of time back, and removes the
pain they already associate with that task. The example fills
every slot for a busy operations lead drowning in onboarding
checklists, so a stranger can picture the saving before they
open the mail. Because each slot is labelled, an outreach
team can swap the name, the thing, and the pain for a new
recipient without rewriting the shape of the line at all.
Re-authored after the competition opened, with a second
worked example kept in the helper notes so the shape can be
tested against a completely different recipient as well.
"""

from pathlib import Path

ENTRY = "Formula: [First name], your [specific thing] + [time saved] - without [pain]? Example: Maya, your onboarding checklist + 3 hours back - without another spreadsheet?"


def formula_comes_first(text: str) -> bool:
    """Confirm the reusable formula leads the entry.

    A formula nobody can find is just an example, so this
    helper requires the entry to open with the word Formula
    and a colon, signalling the template before the sample.
    """
    return text.startswith("Formula:")


def formula_has_refillable_slots(text: str) -> bool:
    """Confirm the formula exposes its slots in brackets.

    Reusability lives in the bracketed slots, so this helper
    checks the first name, specific thing, time saved, and
    pain slots all appear in brackets an outreach team can
    refill for a different recipient or a different offer.
    """
    slots = ["[First name]", "[specific thing]", "[time saved]", "[pain]"]
    return all(slot in text for slot in slots)


def example_is_filled_concretely(text: str) -> bool:
    """Confirm the filled example names a real-feeling case.

    The example has to read like mail a busy stranger would
    open, so this helper requires a named recipient, Maya,
    her onboarding checklist, and a concrete three hours back
    instead of a vague promise of improvement or growth.
    """
    return "Maya, your onboarding checklist + 3 hours back" in text


def pain_is_removed_not_added(text: str) -> bool:
    """Confirm the example removes a familiar pain point.

    The closing hook is relief, not features, so this helper
    requires the line to end by removing another spreadsheet,
    the exact pain an onboarding lead already dreads weekly.
    """
    return text.rstrip().endswith("without another spreadsheet?")


def entry_ends_with_a_question(text: str) -> bool:
    """Confirm both halves end as an opening question.

    A subject line that asks is easier to answer than one
    that announces, so this helper requires the whole entry
    to end with a question mark, keeping the invitation open
    until the recipient decides to click and reply in kind.
    """
    return text.rstrip().endswith("?")


def whole_entry_under_forty_words(text: str) -> bool:
    """Check formula plus example stay under forty words.

    The bounty caps the combined entry at fewer than forty
    words, so this helper counts every word of both halves,
    rejects line breaks, and keeps the whole thing scannable
    at the speed an inbox is normally triaged every morning.
    """
    stripped = text.strip()
    return "\n" not in stripped and len(stripped.split()) < 40


def second_refill() -> str:
    """Show the same formula refilled for a different reader.

    A formula is only proven when it survives a new context,
    so this returns the shape filled for a clinic manager:
    her rota, two hours back, and no Sunday-night spreadsheet.
    """
    return "Priya, your clinic rota + 2 hours back - without the Sunday-night spreadsheet?"


def main() -> None:
    assert entry_ends_with_a_question(ENTRY), "the entry must end with a question"
    assert formula_comes_first(ENTRY), "the formula must lead the entry"
    assert formula_has_refillable_slots(ENTRY), "all four bracketed slots must appear"
    assert example_is_filled_concretely(ENTRY), "the example must be filled concretely"
    assert pain_is_removed_not_added(ENTRY), "the example must remove the spreadsheet pain"
    assert whole_entry_under_forty_words(ENTRY), "formula plus example under 40 words"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(second_refill())


if __name__ == "__main__":
    main()
