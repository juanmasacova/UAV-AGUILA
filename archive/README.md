# Revision 0 archive — the tilt-wing bicopter

Everything from the first configuration of UAV AGUILA, preserved unedited.

**[AGUILA-Rev0-tiltwing-archive.pdf](AGUILA-Rev0-tiltwing-archive.pdf)** — the whole
programme as one document, 66 pages: mission, configuration trade, sizing study,
propulsion study, control-authority analysis, decision log D1–D7, and the requirements
register as it stood.

`rev0-tiltwing/` holds the same material as the original Markdown, plus the MATLAB
sources and the generated tables, for anyone who wants the working files rather than
the document.

## Why it was reversed

The tilt-wing was chosen over a quadplane deliberately, against a trade study that scored
it 2.55 to 4.70, on the grounds that it carries no dead weight in cruise. Over the following
weeks four separate problems were found and patched — no yaw effector, no independent pitch
effector, no motor redundancy, and a transition that crosses a stalled wing — and every one
of them was a hover or transition problem. The configuration had been chosen for its
performance in the one flight phase that was never in doubt. It was reopened in September 2026
before any hardware was ordered.

Nothing here has been edited after the fact. The record of a decision that was reversed with
evidence is worth more than a record that only contains the decisions that survived.
