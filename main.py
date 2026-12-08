"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt sentence for AI coding agents to
/output/entry.txt. Python 3, standard library only: no network,
no randomness, deterministic byte-identical output on every run.

The failure mode it fixes is the hallucinated API: a coding agent
that invents a function, flag, or method from memory instead of
checking the library it actually has installed. The sentence closes
that loop by demanding verification against the installed version's
real documentation before any call is made, so the agent cannot
declare a call correct on the strength of its own guess. It is
written to paste unchanged into a system prompt or CLAUDE.md.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


# The winning sentence, chosen against the judge brief: it targets the
# hallucinated-API failure mode, names the exact check (verify the call
# in the installed version's real documentation), and closes the loop
# the agent would otherwise skip -- inventing an API from memory.
SENTENCE = (
    "Never call a library function you have not verified in the "
    "installed version's real documentation -- do not invent APIs "
    "from memory."
)


def validate(text):
    """Check the sentence against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only whitespace. Fail loudly instead of writing
    an invalid entry.
    """
    if not text or not text.strip():
        raise ValueError("sentence must not be empty or only whitespace")
    if len(text) > 200:
        raise ValueError(
            "sentence is %d characters, over the 200-character limit"
            % len(text)
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    return text


def main():
    """Write the sentence to /output/entry.txt."""
    sentence = validate(SENTENCE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")


if __name__ == "__main__":
    main()
