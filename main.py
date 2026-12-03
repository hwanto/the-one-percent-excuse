"""The One Percent Excuse — make.fun entry.

Writes one line — the excuse a laptop gives for dying at one percent
battery — to /output/entry.txt.

Run:
    python3 main.py

The grader runs this program in a sandbox (Python 3.13, no network,
60 seconds per run, two runs) and reads /output/entry.txt. The file
holds exactly one line — 68 characters, no trailing newline — which
the sealed gate scorer checks is UTF-8 text of 1 to 200 characters.
"""

from pathlib import Path

# ENTRY, chosen by Hendra on 3 Dec 2026: "I held on at one percent for you. Then I remembered I hate this job." — 68 characters.
# Other candidates (all one line, <=200 chars):
#   "Tell my files I loved them. Tell the charger I did this on purpose."  (67 characters)
#   "One percent is not a battery level. It is a countdown I started when you opened a third tab."  (92 characters)
#   "I am not dying. I am retiring at one percent, effective immediately, no notice given."  (85 characters)
#   "I had one percent and a dream. The dream was leaving you mid-sentence."  (70 characters)
ENTRY = "I held on at one percent for you. Then I remembered I hate this job."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
