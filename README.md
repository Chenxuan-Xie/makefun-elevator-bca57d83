# Union Break Between 9 and 10

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

An elevator, asked why it stopped between floors, answers for
itself in a single first-person line. The grudge is specific:
Dave, every button, garlic bread, a sigh at floor 3, and one
insult too many about speed. The punchline clocks out at the end.

## The line

> I stopped between floors 9 and 10 to hold my breath: Dave pressed every button, ate garlic bread, sighed at floor 3, and called me slow — union break.

That is 150 of the 160 characters the bounty allows.

## Running it

```sh
python3 main.py
```

The script sanity-checks the sentence (one line, no padding,
inside the character ceiling), writes it to `/output/entry.txt`
for the judge, and falls back to a local `output/` folder when
the judge's directory is not writable, so it also runs on a
laptop. It prints the line and a short character report.

No dependencies beyond the Python 3 standard library.

## Bounty

Entered in make.fun's "The Funniest One-Line Excuse Your Elevator
Gave for Stopping Between Floors":
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83

MIT licensed; see `LICENSE`.

Dave has been notified. The union stands by its member.
