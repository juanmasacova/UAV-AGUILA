# Mission and requirements

An autonomous VTOL aircraft that carries a 33 cl beverage can to a commanded point, releases
it, and comes back.

That sentence has not changed since the project started. Everything underneath it has.

---

## The programme is a ladder, not a single flight

The previous revision put every capability on one first flight: the aircraft could not hover
without also being a tilt-wing mid-transition. That is the single decision being undone here.

This programme is built as five capability blocks. Each one is flown, measured and written up
before the next is attempted, and each produces a result that survives even if the next block
never works.

| Block | Capability | What it proves | What you get if the programme stops here |
|---|---|---|---|
| **1** | Hover | The airframe flies, the rotors and control allocation work, hover power matches prediction | A flying aircraft with measured performance |
| **2** | Hover delivery | Autonomous waypoint flight and payload release, all in hover | **A complete working mission** — autonomous VTOL delivery, short range |
| **3** | Wing-borne | The aeroplane half works: stall speed, L/D, cruise power against prediction | Validated aerodynamics |
| **4** | Transition | The corridor between hover and cruise, measured | The hard result |
| **5** | Range | 4 km of flight with delivery | The full mission |

**Block 2 is a finished project on its own.** An aircraft that autonomously flies to a point,
drops a payload within a few metres and lands itself is a complete demonstration. Blocks 3 to 5
are upside, and they are the blocks with real risk in them.

---

## Two things this resolved

### The aircraft is designed for 4 km. It is only *tested* in blocks.

There is a trap in staging the test programme: it invites staging the *design* to match, and
sizing the aircraft for the short hover mission that gets flown first.

That does not work here. A wing only earns the mass it costs past about **1.9 km** — a Revision 0
result that is independent of configuration and still stands. An aircraft sized for a 400 m hover
mission has no business carrying a wing at all, and would need redesigning the moment the range
goal came back.

So the design point is the **full 4 km mission**, from the first sizing calculation. The blocks
are a test strategy. They change the order things are proven in, not what is built.

### 4 km *flown*, not 4 km *away*

Part 107 requires visual line of sight, and an aircraft of this size is out of sight long before
4 km. A BVLOS waiver is not a realistic route for a student project, and Part 108 — the rule that
would change this — is still in rulemaking with no date worth planning around.

The energy requirement does not care about the shape of the path. Flying 4 km as a closed circuit
inside visual range demands exactly the same endurance, battery and cruise efficiency as flying
4 km in a straight line, and it is legal.

**M-11 is therefore written as 4 km of flight distance, not 4 km of separation.** No sizing
number changes. The flight test becomes something that can actually be flown.

---

## Requirements

Every requirement names the block that verifies it. Nothing is verified by argument.

### Payload and delivery

| ID | Requirement | Verified in |
|---|---|---|
| M-01 | Carry one 33 cl beverage can, 385 g design mass | Block 1 |
| M-02 | Release the can on command; the can reaches the ground intact | Block 2 |
| M-03 | Release accuracy within **3 m** of the commanded point; 5 m acceptable if 3 m proves disproportionately expensive | Block 2 |

### Takeoff, landing and autonomy

| ID | Requirement | Verified in |
|---|---|---|
| M-04 | Vertical takeoff and landing within a **2 m** circle | Block 1 |
| M-05 | Land within 2 m of the commanded point | Block 1 |
| M-06 | Operator uploads a waypoint mission; the aircraft flies it with no pilot input | Block 2 |
| M-07 | Commanded abort at any point in the mission returns the aircraft to a safe hover or RTL | Block 1 |

### Flight envelope

| ID | Requirement | Verified in |
|---|---|---|
| M-08 | Hover endurance sufficient for the Block 2 mission with payload, reserve excluded | Block 1 |
| M-09 | Wing-borne flight, with stall speed and cruise power measured against prediction | Block 3 |
| M-10 | Transition from hover to wing-borne flight and back | Block 4 |
| M-11 | 4 km total flight distance with payload delivery | Block 5 |

### Constraints

| ID | Constraint | Why |
|---|---|---|
| C-01 | Fixed wing; the rotors tilt, not the wing | Removes the load-bearing pivot and the stalled-wing transition. Costs rotor download — [being quantified](#) before this is closed |
| C-02 | Three rotors; the tail rotor tilts sideways for yaw | Wing rotors give pitch/roll by differential thrust. Yaw can't come the same way — an odd rotor count can't split evenly between spin directions, so any RPM change made for yaw also disturbs pitch/roll. The tail rotor does nothing else, so tilting it sideways gives dedicated yaw authority, decoupled from thrust allocation |
| C-03 | Manufactured with UNC Charlotte Fab Lab processes — laser cutting, CNC, 3D printing | No longer restricted to what fits a 256 mm print bed. Structure is now a free choice |
| C-04 | Components from consumer retail or already owned | Unchanged |
| C-05 | Flown legally under FAA Part 107 — visual line of sight at all times | Drives M-11's circuit form |

---

## Schedule

Target: a defensible aircraft and a flight record by **late January 2027**, ahead of spring
internship applications.

| | |
|---|---|
| Sep – Oct 2026 | Configuration study, sizing, aerodynamic design, structure |
| Nov – Dec 2026 | Build and bench test |
| Dec – Jan | **Block 1** hover, then **Block 2** autonomous delivery |
| Spring 2027 | Blocks 3 – 5 |

Blocks 1 and 2 are inside the window. Blocks 3 to 5 are deliberately outside it — the schedule
is built so that the application deadline lands after a *complete* capability, not in the middle
of the riskiest one.

---

## Not decided

The rotor layout, the download penalty and every dimension of the aircraft. Sizing has not been
re-run for the new configuration and nothing from Revision 0 is being carried across as a number.

Yaw *authority* is decided — the tail rotor tilts sideways, not the wing rotors — but the
mechanism that makes it real is not: tilt travel, servo, pivot geometry, and the moment arm
that sets how much torque it actually buys.
