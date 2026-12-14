"""Mademoiselle at the Kitchen Table v3 - inspired-by perfume recipe entry."""

import os

ENTRY_TEXT = """Mademoiselle at the Kitchen Table (10 ml spray)
You need: 10 ml glass spray bottle, dropper, funnel, perfumer's alcohol or 95% vodka. Add into the bottle, in order:
1. Base: 4 drops white musk oil, 3 drops patchouli oil, 2 drops vetiver oil, 2 drops vanilla extract.
2. Heart: 4 drops May rose oil, 3 drops jasmine oil, 3 drops lychee oil.
3. Top: 14 drops Sicilian orange oil, 8 drops bergapten-free bergamot oil.
4. My twist: 1 drop pink peppercorn oil, like a freshly peeled orange at the sink.
5. Fill to 10 ml with alcohol, cap, shake 30 seconds, rest 1 hour (no long maceration), shake again.
Patch-test your inner elbow first; spray wrists and neck, not your face. Bright citrus first, May rose-jasmine-lychee heart, then clean white musk, soft vanilla, earthy patchouli-vetiver."""


def validate_entry(text):
    """Check the entry fits the 1-800 character bounty limit."""
    if not 1 <= len(text) <= 800:
        raise ValueError("entry text must be 1-800 characters")
    return text


def write_entry():
    """Write entry.txt to the output dir first; local copy is best-effort."""
    validate_entry(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(target, 0o644)
    write_local_copy()
    return target


def write_local_copy():
    """Best-effort local copy beside main.py; never blocks the output."""
    try:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    path = write_entry()
    print(path)
    print(len(ENTRY_TEXT))
