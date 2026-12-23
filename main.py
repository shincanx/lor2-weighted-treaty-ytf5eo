"""A tiny treaty office for one unanswered message.

The scene is domestic and oddly formal: a cat has settled on a chest
with the full authority of paperwork nobody remembers signing.
Moving would be easy physically and impossible socially, which is
exactly why the excuse works. The program therefore does one small,
careful job: it writes a single sentence, unchanged, to the output
folder the grader provides, and then it stops talking.

Design notes for this particular excuse:
- The cat is not described as cute; cuteness would soften the joke.
- The chest matters because typing would require disturbing the cat.
- The legal-document comparison turns stillness into an obligation.
- The treaty at the end raises a nap into international diplomacy.
- Nothing in the line blames a phone, a battery, or a network.
- The apology comes first, so the absurdity still sounds sincere.
- One sentence only, because a second would break the spell.
"""

import os


# The exact sentence, kept as one literal so it can be audited at a
# glance. Splitting it across variables would invite a stray space,
# and a stray space is how a clean one-liner gets muddy.
ENTRY_TEXT = (
    "Sorry, my cat sat on my chest like a weighted legal document, "
    "and moving to type would have voided the treaty."
)


def check_sentence(text):
    """Return the text after a few quiet sanity checks.

    These checks mirror the bounty gate in miniature: the sentence
    must be non-empty, short enough to fit the limit, free of links
    and handles, and finished with exactly the punctuation it has.
    They never rewrite the line; they only refuse surprises.
    """
    if not text.strip():
        raise ValueError("the treaty office produced an empty page")
    if len(text) > 240:
        raise ValueError("the excuse outgrew its single sentence")
    if "http" in text or "@" in text:
        raise ValueError("links and handles are not invited here")
    if not text.endswith("."):
        raise ValueError("a treaty should end with a full stop")
    # One full stop, at the end: the whole joke must land in a
    # single breath, with no second sentence sneaking in behind it.
    if text.count(".") != 1:
        raise ValueError("this excuse travels as one sentence only")
    return text


def write_entry():
    """Write entry.txt into the grader's output directory.

    The directory comes from the environment, read inline here so
    there is no ambiguity about where the file belongs. It is
    created if missing, because a fresh sandbox may hand over a
    path whose parent exists but whose folder does not yet.
    """
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    sentence = check_sentence(ENTRY_TEXT)
    destination = os.path.join(output_dir, "entry.txt")
    # A trailing newline keeps the file friendly to ordinary tools
    # while leaving the sentence itself exactly as written above.
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    return destination


def main():
    """Entry point: file the excuse, print where it went, done."""
    path = write_entry()
    print(f"entry written to {path}")


if __name__ == "__main__":
    main()
