# Entry for "Standup Alibi Sprint" — a make.fun one-liner.
import os

TEXT = "Sorry I missed standup — my standing desk rose to full height at 6 AM, achieved brief sentience, and blocked the door demanding a retrospective."
LIMIT = 180


def entry() -> str:
    text = TEXT.strip()
    assert text, "standup excuse must not be empty"
    assert len(text) <= LIMIT, "standup excuse is over the 180 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
