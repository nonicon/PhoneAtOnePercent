"""PhoneAtOnePercent: a dying phone's final excuse.

Writes one funny line, in the phone's own voice, to entry.txt in the
output directory. The line is a dramatic set of last words: apologies
to the charger, a confession of love for Wi-Fi, and one last twist
about those 2 a.m. texts.
"""

import os
import shutil

LINE = (
    "Tell the charger I'm sorry, Wi-Fi I loved her, and your ex that "
    "the 2 a.m. texts weren't the wine\u2014they were me."
)


def main() -> None:
    """Write the excuse to entry.txt, cleaning only the output contents."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
