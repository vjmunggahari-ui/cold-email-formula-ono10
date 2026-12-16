"""Write one reusable cold email formula to entry.txt (deterministic)."""
import os
from pathlib import Path

TEXT = """Cold Email Formula - any product, copy and send

Fill: {{first_name}} {{company}} {{trigger}} {{pain}} {{product}} {{peer}} {{proof}} {{sender}}
(trigger: hiring/funding/launch; proof: result + number)

Subject (pick one):
1. {{company}} + {{pain}}?
2. quick idea for {{company}}
3. saw {{trigger}}
4. {{pain}}, {{first_name}}?

Hi {{first_name}},

Saw {{trigger}} at {{company}}. Teams at that stage usually hit {{pain}} - is that showing up for you too?

We help teams fix that with {{product}}. {{peer}} used it to {{proof}}.

Worth a 15-min look this week? I will map it to {{company}} live, no deck. Reply "later" if timing is off.

Thanks,
{{sender}}

Follow-up, day 3 (same thread):
{{first_name}}, one useful bit: how {{peer}} got {{proof}}. Want the 2-min teardown for {{company}}? Reply "send" and it is yours.

Breakup, day 10:
Close the loop, {{first_name}}? Reply 1 = teardown, 2 = later, 3 = not relevant.
"""


def main() -> None:
    assert TEXT.endswith("\n") and not TEXT.endswith("\n\n")
    assert len(TEXT) <= 1000, len(TEXT)
    for token in ("{{first_name}}", "{{company}}", "{{trigger}}", "{{pain}}",
                  "{{product}}", "{{proof}}"):
        assert token in TEXT, token
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote {out / 'entry.txt'} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
