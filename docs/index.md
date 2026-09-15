# UAV AGUILA

**An autonomous VTOL aircraft that carries a can to a point, drops it, and comes back.**

One person, one full engineering cycle: requirements, trade studies, analysis, CAD, manufacture,
flight test. This site is the working record — it fills in as the work is done, not before.

!!! info "Revision 1 — reset, September 2026"

    The configuration was reopened and changed. The aircraft is now a **fixed wing with three
    tilting rotors**, not a two-motor tilt-wing. Sizing, structure and hardware are all back to
    open; nothing has been carried across as a number.

---

## Where it stands

**Mission and requirements: set.** [Read them →](mission.md)

**Everything else: open.** The rotor layout, the download penalty that decides where the rotors
sit, and every dimension of the aircraft. That work starts now.

---

## What happened to Revision 0

UAV AGUILA began as a two-motor tilt-wing bicopter. That configuration was chosen deliberately
over a quadplane, against a trade study that scored it 2.55 to 4.70, because a tilt-wing carries
no dead weight in cruise. Over the following weeks four separate problems surfaced and were
patched — no yaw effector, no independent pitch effector, no motor redundancy, and a transition
that crosses a stalled wing — and every one of them turned out to be a hover or transition
problem. The configuration had been optimised for the one flight phase that was never in doubt.
It was reversed before any hardware was ordered.

The full record is kept, unedited:
**[Revision 0 archive (PDF, 66 pages)](https://github.com/juanmasacova/UAV-AGUILA/blob/main/archive/AGUILA-Rev0-tiltwing-archive.pdf)**
— mission, configuration trade, sizing study, propulsion study, control-authority analysis and
the full decision log.

Some of it survives the reset intact, because it never depended on the configuration: the
propeller efficiency model and its calibration, the Kv-independence result, and the finding that
a wing only earns its mass past about 1.9 km. Those are in [Notes](blog/index.md).
