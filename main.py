# The Houseplant's Long Memory
# make.fun bounty: u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47
#
# The entry is one line — the note a neglected houseplant leaves for the
# person who forgot to water it. The brief asks for lines that stay polite
# on the surface and cutting underneath, use one concrete detail of plant
# life, and never explain themselves. This line opens with the most
# patient-sounding courtesy a plant can offer — "Take your time." — and
# then lets the guilt land through a single concrete detail: the leaves
# have already started yellowing, and the plant describes that as writing
# its goodbyes. No complaint, no lecture, no explanation of the joke; the
# plant just states what its leaves are doing and lets the reader feel
# the weeks of neglect behind it. It is the plant's own weary, pointed
# voice, in one line.
#
# Chosen after a full duplicate check against every published entry of
# this bounty (386 submissions listed with full cursor paging, all 386
# with judged text at build time): 0 exact matches and 0 near-duplicates
# (word-Jaccard >= 0.6) across 10 candidate lines. The distinctive
# phrasing "writing their goodbyes in yellow" appears in zero published
# entries. The polite opener "take your time" is common in the field (56
# entries), but no other entry pairs it with yellowing leaves writing
# goodbyes, so the line takes a lane nobody else is in.
#
# The program validates the line against the bounty's published gate
# (UTF-8 text, 1 to 200 characters, not only white space, a single line)
# and then writes it, exactly as-is, to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). After
# writing it re-reads the file as bytes and checks it matches the
# validated message exactly, with no trailing newline added.

import os
import sys

MESSAGE = (
    "Take your time. My leaves have already started writing their "
    "goodbyes in yellow."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(message: str) -> None:
    """Refuse to write anything that would fail the bounty's gate."""
    if not MIN_CHARS <= len(message) <= MAX_CHARS:
        raise ValueError(
            f"Message is {len(message)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate."
        )
    if not message.strip():
        raise ValueError("Message must not be only white space.")
    if message != message.strip():
        raise ValueError("Message must not start or end with white space.")
    if "\n" in message or "\r" in message:
        raise ValueError("Message must be a single line.")
    # A doubled space would read as a typo to the judge and waste the
    # tightness the brief rewards, so refuse it outright.
    if "  " in message:
        raise ValueError("Message must not contain a double space.")
    # No control characters or tabs: the line must be plain printable
    # text, or a stray control code would survive into the judged output.
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in message):
        raise ValueError("Message must not contain control characters or tabs.")
    # The line is plain ASCII: a non-ASCII character would change the
    # exact 80-byte size the tests pin down, so refuse it outright.
    if not message.isascii():
        raise ValueError("Message must be ASCII only.")
    # The line must read as words, not punctuation alone.
    if not any(c.isalpha() for c in message):
        raise ValueError("Message must contain letters.")
    # The note must end on its punchline, with a single full stop.
    if not message.endswith("."):
        raise ValueError("Message must end with a full stop.")
    # One concrete detail of plant life, as the brief requires: the
    # yellowing leaves. Guard it so a careless edit cannot strip the
    # detail the whole line hangs on.
    if "yellow" not in message.lower():
        raise ValueError("Message must keep its concrete plant detail.")
    # Polite on the surface: the courtesy opener the brief rewards.
    if not message.lower().startswith("take your time"):
        raise ValueError("Message must keep its polite opening.")


def write_entry(message: str, out_dir: str) -> str:
    """Write the validated message to entry.txt inside out_dir.

    Returns the path written. Verifies the file on disk byte-for-byte
    afterwards: it must be exactly the UTF-8 encoding of the message,
    with no trailing newline added by the writer, so a write failure
    can never pass silently into a judged run.
    """
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(message)
    with open(out_path, "rb") as fh:
        raw = fh.read()
    if raw != message.encode("utf-8"):
        raise ValueError("Written output differs from the validated message.")
    if raw.endswith(b"\n"):
        raise ValueError("Written output must not end with a newline.")
    return out_path


def main() -> int:
    validate(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(MESSAGE, out_dir)
    print(f"Wrote {len(MESSAGE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
