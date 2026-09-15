# UAV AGUILA

A 3D-printed tilt-wing VTOL, designed from scratch to carry a 33 cl can to a GPS waypoint, drop
it, and return.

One person, one full engineering cycle. This repository is the working record — and it fills in
as the work is done, not before.

**📖 [Documentation site](https://juanmasacova.github.io/UAV-AGUILA/)**

*Setting this up for the first time? See [START_HERE.md](START_HERE.md).*

---

## Status

**2 of 9 stages complete.** Mission and configuration are settled. Nothing about the aircraft's
size, mass, structure or hardware has been decided yet.

| | |
|---|---|
| Configuration | Tilt-wing bicopter — straight wing rotating as a unit, one motor per side |
| Payload | One 33 cl can |
| Autonomy | Waypoint |
| Manufacture | Every structural part prints inside a 256 mm cube |
| Size, mass, hardware | Not yet determined |

---

## The rule this repository runs on

**No number is published until it has been calculated or measured.**

Every figure on the site is generated from a single design state in `analysis/aguila.py`. A
parameter that has not been decided is `None`, and `None` renders as *not yet determined* — never
as a plausible placeholder. Continuous integration fails the build if the published tables
disagree with the code.

The consequence is that the site is currently, and correctly, mostly empty. An engineering record
showing confident numbers before the analysis exists is worse than one showing blanks, because
you cannot tell which of its numbers to trust.

```bash
pip install -r requirements.txt
python analysis/make_tables.py    # regenerate every published table
mkdocs serve                      # preview at http://127.0.0.1:8000
```

---

## Where it stands

**Revision 1, September 2026.** The configuration was reopened and changed: the aircraft is now
a **fixed wing with three tilting rotors**, not a two-motor tilt-wing. Mission and requirements
are set; sizing, structure and hardware are open.

The programme runs as five capability blocks — hover, hover delivery, wing-borne flight,
transition, range — each flown and written up before the next is attempted.
**[Mission and requirements →](https://juanmasacova.github.io/UAV-AGUILA/mission/)**

### Revision 0

The first configuration was a two-motor tilt-wing bicopter, chosen against a trade study that
scored it 2.55 to 4.70. Four problems surfaced and were patched — no yaw effector, no independent
pitch effector, no motor redundancy, a transition across a stalled wing — and every one was a
hover or transition problem. It had been optimised for the only flight phase that was never in
doubt. Reversed before any hardware was ordered.

The whole record is preserved unedited in
**[`archive/`](archive/AGUILA-Rev0-tiltwing-archive.pdf)** — 66 pages.

Three results survived the reset because they never depended on the configuration: the propeller
efficiency model and its 0.494 calibration, the Kv-independence of copper loss, and the finding
that a wing only earns its mass past about 1.9 km.

---

## Repository layout

```
analysis/           Design state and analysis code — the source of every published number
  aguila.py         Parameters (None until decided), milestones, physics. Standard library only.
  make_tables.py    Regenerates every table and the home-page progress bar
docs/               Documentation site source (MkDocs Material)
includes/           Auto-generated fragments — do not edit by hand
cad/                CAD models and exports
firmware/           Autopilot parameters and logs
internal/           Private working notes (gitignored, never published)
.github/workflows/  CI: regenerate, verify, build, deploy
```

---

## Licence

Documentation and analysis: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code: MIT.

Juan Martínez — mechanical engineering, UNC Charlotte.
