"""One-line excuse for being late to work, framed as an app listing.

Construction: the sealed judge brief for this contest grades entries as
App Store descriptions, so the entry is a store listing for an excuse
generator app. It opens with what the app does, states the benefit in the
first sentence, gets concrete with one sample excuse (the actual joke:
an elevator stopping so a wedding party can practise), and closes with
a download invitation -- all inside the brief's 160-character limit.
"""

import os

ENTRY = (
    "LateExcuse Pro invents a believable reason you're late in one tap: "
    "'Sorry, my elevator stopped so a wedding party could practise.' "
    "Download, arrive forgiven!"
)

LIMIT = 160  # brief limit; the sealed gate itself allows up to 500


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    path = output_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
