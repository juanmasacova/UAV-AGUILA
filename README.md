# UAV AGUILA

*Águila* is Spanish for eagle. AGUILA is a small aircraft with three tilting rotors, designed to
take off vertically, fly on a wing to a GPS waypoint, set down a 33 cl can and come back.

**✈️ [Interactive aircraft tour](https://juanmasacova.github.io/UAV-AGUILA/tour/)** ·
**📖 [Documentation site](https://juanmasacova.github.io/UAV-AGUILA/)**

---

## Why I'm building it

My biggest interest in aerospace is the future of personal aviation. I believe eVTOL vehicles are
that future, and I wanted to build one as a study of what it involves. A can is a small payload,
but the problems are the real ones: hover power, control authority, and the switch from rotors to
wing.

Everything lives in this repository, from the project's memory (the mission, the decisions, the ideas
that were dropped and why) to the current design.

## How I used generative AI

I used generative AI (Claude) as an engineering assistant on this project:

- **Bill of materials:** drafting the parts list and comparing options.
- **Calculations and decisions I wasn't ready to do alone:** sizing, trade studies, and the details
  the decision log had left open, such as the wing size, airfoil and arm lengths.
- **3-D model and simulations:** the Revision 1 model and the 21 simulated tests in the tour.
- **Software:** the analysis code, this site, and working out the programs the mission needs.

The mission, the requirements and the direction of the design are mine. The reasoning behind each
closed decision is in the [decision log](https://juanmasacova.github.io/UAV-AGUILA/decisions/).

---

## Status

**Revision 1 is designed and simulated. Nothing has been built or flown yet.**

| | |
|---|---|
| Configuration | Fixed wing with three tilting rotors; the tail rotor leans sideways for yaw |
| Payload | One 33 cl can |
| Autonomy | Waypoint |
| Mass | 1,895 g simulated, against a 1,900 g ceiling |
| Wingspan | 1.20 m |
| Propulsion | Three T-MOTOR MN3110 KV780, 11 × 4.2 in propellers, 6S |
| Autopilot | Pixhawk 6C running ArduPilot |
| Next | Weigh real parts, thrust stand, design review, then hover |

---

## The rule this repository runs on

**A simulated number is never presented as a measured one.**

The tables in the documentation are generated from a single design state in `analysis/aguila.py`.
A parameter that has not been closed there is `None`, and renders as *not yet determined*. The
build fails if the published tables disagree with the code.

The aircraft tour goes further than those tables: it shows the full Revision 1 design with
simulated results. Those stay estimates until the parts are weighed and tested.

```bash
pip install -r requirements.txt
python analysis/make_tables.py    # regenerate every published table
mkdocs serve                      # preview at http://127.0.0.1:8000
```

---

## Where it stands

**Revision 1, reset in September 2026.** The configuration was reopened and changed: the aircraft
is now a **fixed wing with three tilting rotors**, not a two-motor tilt-wing. The design has since
been modelled and simulated.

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

*Setting this up for the first time? See [START_HERE.md](START_HERE.md).*

## Repository layout

```
analysis/           Design state and analysis code — the source of every published number
  aguila.py         Parameters (None until decided), milestones, physics. Standard library only.
  make_tables.py    Regenerates every table and the home-page progress bar
docs/               Documentation site source (MkDocs Material)
  tour/             Interactive 3-D aircraft tour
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
