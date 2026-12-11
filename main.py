"""Entry generator: writes the competition entry to entry.txt."""

import os

# The entry is the honest restart notice: the update costs every unsaved
# tab, including the one you swore you would read later.
ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs will close "
    "now, including the one you swore you'd read later. The paragraph you "
    "were about to finish goes with them."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
