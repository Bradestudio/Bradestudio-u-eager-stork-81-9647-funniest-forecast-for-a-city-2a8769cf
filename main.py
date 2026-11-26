"""Funniest Forecast for a City That Isn't — make.fun bounty entry.

Writes one forecast line (116 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback OUTPUT_DIR, then /output). Stdlib only,
no network, deterministic: the same bytes on every run.

The line is a weather bulletin for Blorptown, a city that does not
exist: sunny and 75, but the rain falls sideways — and then, absurdly,
your picnic gets rained on twice. The joke comes from the weather
itself, in flat official forecast phrasing that breaks as it goes.
"""

import os
import sys

ENTRY = (
    "Blorptown: sunny, 75, with a 90% chance of rain falling "
    "sideways and a 100% chance your picnic gets rained on twice."
)


def main():
    line = ENTRY
    if not line or not line.strip():
        sys.exit("entry line is blank")
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line")
    if not 1 <= len(line) <= 120:
        sys.exit("entry line must be 1-120 characters, got %d" % len(line))
    if line != line.strip():
        sys.exit("entry line must not start or end with whitespace")
    if "  " in line:
        sys.exit("entry line must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        sys.exit("entry line must not contain control characters")
    if len(line.split()) < 8:
        sys.exit("entry line too short to land the forecast, got %d words"
                 % len(line.split()))
    if not line.startswith("Blorptown:"):
        # The invented city must never silently go missing from the line.
        sys.exit("entry line must name the invented city Blorptown")
    if "rained on twice" not in line:
        sys.exit("entry line must end with the rained-on-twice punchline")
    if not line.endswith("rained on twice."):
        # The punchline is the last thing the judge reads: pin it down.
        sys.exit("entry line must end with 'rained on twice.'")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated line, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated line")
    print("wrote %s (%d chars, %d bytes)" % (path, len(line), len(data)))


if __name__ == "__main__":
    main()
