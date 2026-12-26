"""One Percent, One Last Line.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
159 characters. The judge wants the last words of a
smartphone clinging to 1 percent battery: the laugh first,
then the voice of the dying phone — dramatic, a little
desperate — then sharp wording with the punch at the end,
in clean everyday humor anyone gets at once.

How the line was built:
- It starts mid-emergency. "Quick, before I die" is the
  phone spending its last percent on urgency, and the colon
  promises a final report.
- The report is two reassurances and a confession, in
  rising order. Photos backed up: the responsible phone.
  Screenshots are evidence: the phone that has seen things.
  Then the grudge it has carried in silence — your ringtone,
  hated since a specific year, because a dying phone with a
  dated grudge is funnier than a dying phone with a vague
  one.
- The punch is the ending itself. The phone turns at last
  to its charger, starts the most dramatic sentence of its
  life, and the battery cuts it off mid-word. The line does
  not describe dying at 1 percent; it dies at 1 percent,
  on the page, which is the one trick only this prompt
  allows.
- No jargon, no pun to explain, nothing crude: a casual
  reader gets every beat in one pass, and the last beat
  lands because the sentence physically cannot finish.

The program writes the line deterministically; --selftest
audits the gate length and the beats the judge weighs.
"""

import os
import sys

TEXT = (
    "Quick, before I die: your photos are backed up, your "
    "screenshots are evidence, and I've hated your ringtone "
    "since 2023. Tell my charger I lov—"
)

LIMIT = 159


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if not text.endswith("lov—"):
        problems.append("must die mid-word, not trail off politely")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the emergency": text.startswith("Quick, before I die:"),
        "the reassurance": "photos are backed up" in text,
        "the phone that has seen things": "screenshots are evidence" in text,
        "the dated grudge": "hated your ringtone since 2023" in text,
        "the turn to the charger": "Tell my charger I" in text,
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    # Second pass: the battery is the clock. The line must spend
    # its last percent in order (reassure, confess, grudge, love)
    # and the cut-off must be the final character, nothing after.
    if not text.endswith("—") or text.count("—") != 1:
        problems.append("one cut-off, at the very end")
    order = [text.find(word) for word in
             ("backed up", "evidence", "ringtone", "charger")]
    if order != sorted(order) or -1 in order:
        problems.append("last words in order: backup to charger")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
