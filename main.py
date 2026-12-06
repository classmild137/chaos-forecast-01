"""The 2027 Chaos Forecast Open entry for make.fun bounty
u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.

The program writes a single line of 140 characters or fewer to
/output/entry.txt: a forecast of how chaotic the 2027 economic
crisis will be.

The line follows the judge's brief: one concrete scene, one number,
one thing a person would say out loud. A port stacked with 40,000
containers nobody can afford to unload is a photographable trade
shock — credit frozen, goods stranded, the crisis visible as steel
boxes going nowhere — and the dock boss's shrug lands it in one
hearing. The output is fully deterministic: the same line, byte for
byte, on every run.
"""

import os

ENTRY_LINE = (
    "In 2027 the port stacks 40,000 containers nobody can afford "
    "to unload, and the dock boss shrugs: 'The cargo's here. "
    "The money isn't.'"
)


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 140, "entry line outside 1-140 chars"
    assert "\n" not in ENTRY_LINE.strip(), "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and verify: the file the judge reads must be exactly
    # the line plus one trailing newline, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == ENTRY_LINE + "\n", "entry.txt round-trip mismatch"
    print(ENTRY_LINE)
    print(f"characters: {len(ENTRY_LINE)}")


if __name__ == "__main__":
    main()
