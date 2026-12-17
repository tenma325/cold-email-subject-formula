"""A subject-line template with four holes and one worked example.

Cold email lives or dies in the half second a stranger gives
an inbox row, so this entry spends that half second on a
shape instead of a slogan. The shape has four labelled holes:
who it is for, one concrete thing that belongs to them, how
much time comes back, and which familiar annoyance disappears.
A filled example rides along underneath the template, aimed
at an operations lead named Maya whose onboarding checklist
has eaten her week, promising three hours back and an end to
spreadsheet sprawl. Keeping template and example in a single
short entry lets a reader judge both the idea and its proof
without opening anything, which is exactly the test a real
subject line has to pass in the wild every single morning.
"""

from pathlib import Path

ENTRY = "Formula: [First name], your [specific thing] + [time saved] - without [pain]? Example: Maya, your onboarding checklist + 3 hours back - without another spreadsheet?"


def template_leads(text: str) -> bool:
    """Check the reusable template is the first thing on the line.

    Readers who only skim the opening words should still
    leave knowing a formula exists, so the entry must begin
    with the word Formula followed by its colon.
    """
    return text.startswith("Formula:")


def holes_are_labelled(text: str) -> bool:
    """Check all four fill-in holes appear in square brackets.

    The brackets are the user interface of the formula: a
    sender should be able to spot every hole at a glance
    and know precisely what kind of word belongs in it.
    """
    holes = ["[First name]", "[specific thing]", "[time saved]", "[pain]"]
    return all(hole in text for hole in holes)


def example_names_maya(text: str) -> bool:
    """Check the worked example is about a specific person's week.

    Vague examples persuade nobody, so the filled half must
    name Maya, point at her onboarding checklist, and attach
    a number to the promise: three hours handed back.
    """
    return "Maya, your onboarding checklist + 3 hours back" in text


def relief_closes_the_line(text: str) -> bool:
    """Check the entry ends by removing a pain, not adding features.

    The last impression is relief from another spreadsheet,
    because a busy reader remembers what a message saves
    them from far longer than what it offers them.
    """
    return text.rstrip().endswith("without another spreadsheet?")


def question_mark_ending(text: str) -> bool:
    """Check the whole entry closes as a question.

    Questions invite a reply in a way announcements never
    do, so both the template and its example are phrased
    to end on a question mark rather than a full stop.
    """
    return text.rstrip().endswith("?")


def under_forty_words(text: str) -> bool:
    """Check template plus example stay below the word ceiling.

    Forty words is the bounty's ceiling for the pair, so
    this helper counts every word on the single line and
    rejects any draft that smuggles in a line break.
    """
    cleaned = text.strip()
    return "\n" not in cleaned and len(cleaned.split()) < 40


def alternate_filling() -> str:
    """Fill the same holes for a completely different reader.

    A night-shift nurse coordinator gets her own version:
    her rota, ninety minutes back, and no phone tag with
    the agency. If the shape survives the transplant, the
    formula is genuinely reusable and not a one-off joke.
    """
    return "Sam, your night rota + 90 minutes back - without the Monday agency phone tag?"


def main() -> None:
    assert template_leads(ENTRY), "the template must lead"
    assert holes_are_labelled(ENTRY), "all four bracketed holes must appear"
    assert example_names_maya(ENTRY), "the example must be concrete"
    assert relief_closes_the_line(ENTRY), "relief must close the line"
    assert question_mark_ending(ENTRY), "the entry must end with a question"
    assert under_forty_words(ENTRY), "template plus example under forty words"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(alternate_filling())


if __name__ == "__main__":
    main()
