# Decision log

Every decision that shapes the aircraft, with the evidence behind it. A trade study that only
records the winner is not much use six months later when someone asks why.

Revision 0's decisions are not here. They belong to a configuration that no longer exists and
are preserved in the [archive](https://github.com/juanmasacova/UAV-AGUILA/blob/main/archive/AGUILA-Rev0-tiltwing-archive.pdf).

--8<-- "includes/decided.md"

---

## General arrangement

Everything below, drawn. Blue is decided; orange is a symbol with the rule that will set it.
The sheet is generated from the same design state as every table on this site, so a parameter
that stops being `None` in `analysis/aguila.py` turns from a symbol into a dimension here
without anyone redrawing anything.

<figure class="viz-fig" markdown="0">
<img src="../assets/general-arrangement.svg" alt="Three-view general arrangement of UAV AGUILA
showing plan, side and front views, a tail rotor yaw detail, a block of decided parameters and
a block of undecided ones." style="width:100%;background:#fff;border-radius:4px"/>
<figcaption>General arrangement, Revision 1. Drawn to an illustrative proportion so the views
read — scale nothing off it, use the rules.</figcaption>
</figure>

---

## D1 — Yaw effector { #d1-yaw }

**Closed. The tail rotor tilts sideways. The wing rotors do pitch and roll only.**

Three rotors cannot split evenly between rotation directions, so there is no RPM change that
shifts net reaction torque without also disturbing the pitch/roll thrust balance. Yaw on an odd
rotor count is a coupled term, not a free axis, and its bandwidth is motor spool-up rather than
control loop. A sideways-tilting tail rotor at the end of the boom is the standard tricopter
answer: dedicated, decoupled, servo-bandwidth.

Written up in [A third rotor doesn't buy you free yaw](blog/posts/2026-09-14-a-third-rotor-doesnt-buy-free-yaw.md).
The mechanism's travel, servo and moment arm are all still open.

## D2 — Design mass ceiling { #d2-mass }

**Closed. 1.9 kg.**

The expectation is about 1.7 kg. The design is sized to 1.9 so that the difference, if it
materialises, is spent on speed or power — never absorbed as mass growth. A ceiling that gets
raised once has no function.

Everything downstream keys off it: 633 g of hover thrust per rotor, and 243 W of hover power on
the 11 inch disk.

## D3 — Propulsion { #d3-propulsion }

**Closed. Three T-MOTOR MN3110 KV780, 11 × 4.2 MS1101 propellers, Flycolor Raptor 5 35 A ESCs,
on the 6S packs already owned.**

The motor was chosen against four alternatives on measured data, mass and thermal margin. The
MN3110 is the only candidate that publishes a full thrust table, supports 6S, and clears T/W 2.0
on an 11 inch prop — 1260 g per rotor at 9,000 RPM, against 633 g needed to hover.

**Kv and voltage are the same decision.** A motor's speed is Kv × volts, so KV470 on 6S and
KV700 on 4S are the same machine at the same RPM. Copper loss at a given thrust is
[independent of Kv](blog/posts/2026-09-08-kv-is-a-gear-ratio.md), so 4S buys no efficiency and
the owned 6S packs stay.

**The condition that comes with it.** 780 Kv on 6S is about 17,000 RPM unloaded, far past what an
11 inch prop tolerates. The autopilot's output is capped so 9,000 RPM is the ceiling. This is a
configuration step that can destroy a propeller if it is got wrong, and it is verified on the
thrust stand before the first hover, not in the air.

**10 inch was considered and dropped.** Reaching T/W 1.8 on a 10 inch disk needs roughly
10,250 RPM, which is exactly APC's published limit for a 10 inch multirotor propeller
(105,000 ÷ diameter). No margin at all. The 11 inch reaches the same thrust at 9,000 RPM.

## D4 — Avionics { #d4-avionics }

**Closed on availability, not on cost.** Pixhawk 6C, PM02 V3 power module, Micro M10 GNSS,
and a separate Matek servo BEC.

The layout needs 3 motor outputs and 7 servo outputs: two rotor tilt, one tail yaw tilt, two
aileron, one elevator, one payload release. ArduPilot handles it as a tiltrotor quadplane —
`Q_FRAME_CLASS=7`, front rotors in `Q_TILT_MASK`, the tail yaw servo as Motor 7 with
`Q_M_YAW_SV_ANGLE` limiting its travel.

Three builds were priced. The propulsion and the servos are identical in all three — the entire
spread is avionics.

<figure class="viz-fig" markdown="0">
<svg class="viz" viewBox="0 0 760 340" width="100%" role="img"
     aria-label="Stacked bar chart of build cost. Build A totals 786 dollars, of which 307 is propulsion, 360 avionics and 118 actuators. Build B totals 538 dollars, of which 307 is propulsion, 112 avionics and 118 actuators. Build C totals 490 dollars, of which 275 is propulsion, 97 avionics and 118 actuators. Propulsion and actuators are nearly identical across all three; avionics accounts for the whole difference.">
  <rect x="90" y="22" width="12" height="12" fill="var(--series-1)"/>
  <text class="tick" x="108" y="32">Propulsion</text>
  <rect x="200" y="22" width="12" height="12" fill="var(--series-2)"/>
  <text class="tick" x="218" y="32">Avionics</text>
  <rect x="290" y="22" width="12" height="12" fill="var(--viz-mute)" opacity="0.45"/>
  <text class="tick" x="308" y="32">Actuators — identical in all three</text>

  <g class="grid-group">
    <line class="grid" x1="242.5" y1="50" x2="242.5" y2="276"/>
    <line class="grid" x1="395.0" y1="50" x2="395.0" y2="276"/>
    <line class="grid" x1="547.5" y1="50" x2="547.5" y2="276"/>
    <line class="grid" x1="700.0" y1="50" x2="700.0" y2="276"/>
    <text class="tick" x="90.0"  y="296" text-anchor="middle">0</text>
    <text class="tick" x="242.5" y="296" text-anchor="middle">200</text>
    <text class="tick" x="395.0" y="296" text-anchor="middle">400</text>
    <text class="tick" x="547.5" y="296" text-anchor="middle">600</text>
    <text class="tick" x="700.0" y="296" text-anchor="middle">800</text>
  </g>

  <rect x="90"     y="60" width="234.2" height="46" fill="var(--series-1)"/>
  <rect x="324.2"  y="60" width="274.8" height="46" fill="var(--series-2)"/>
  <rect x="599.0"  y="60" width="90.0"  height="46" fill="var(--viz-mute)" opacity="0.45"/>
  <text class="lab" x="82" y="80" text-anchor="end" fill="var(--viz-ink)">A — Pixhawk</text>
  <text class="labsub" x="82" y="95" text-anchor="end">625 g</text>
  <text class="cross-label" x="697" y="89">$786</text>

  <rect x="90"     y="140" width="234.2" height="46" fill="var(--series-1)"/>
  <rect x="324.2"  y="140" width="85.8"  height="46" fill="var(--series-2)"/>
  <rect x="409.9"  y="140" width="90.0"  height="46" fill="var(--viz-mute)" opacity="0.45"/>
  <text class="lab" x="82" y="160" text-anchor="end" fill="var(--viz-ink)">B — Wing FC</text>
  <text class="labsub" x="82" y="175" text-anchor="end">540 g</text>
  <text class="cross-label" x="508" y="169">$538</text>

  <rect x="90"     y="220" width="209.7" height="46" fill="var(--series-1)"/>
  <rect x="299.7"  y="220" width="74.3"  height="46" fill="var(--series-2)"/>
  <rect x="374.0"  y="220" width="90.0"  height="46" fill="var(--viz-mute)" opacity="0.45"/>
  <text class="lab" x="82" y="240" text-anchor="end" fill="var(--viz-ink)">C — Budget</text>
  <text class="labsub" x="82" y="255" text-anchor="end">490 g</text>
  <text class="cross-label" x="472" y="249">$490</text>

  <text class="axis" x="90" y="326">component cost [USD], excluding shipping</text>
</svg>
<figcaption>Where the money goes. Propulsion and actuators are fixed by D3 and by the servo
count; avionics accounts for the entire $296 spread between the cheapest and the dearest build.</figcaption>
</figure>

### What separates them

| | **A — Pixhawk** | **B — Wing FC** | **C — Budget** |
|---|---|---|---|
| Flight controller | Pixhawk 6C, $180 | Matek F405-WMN, $67 | SoloGood F405 Wing, $52 |
| Processor | STM32H743, dual IMU | STM32F405 | STM32F405 |
| Current sensor | PM02 V3, +$25 | on board | on board |
| Servo power | Matek servo PDB, +$25 | 5 A BEC on board | 4 A BEC on board |
| PWM outputs | 14 | 12 | unverified |
| GNSS | Micro M10, $36 | HGLRC M100-5883, $20 | HGLRC M100-5883, $20 |
| Telemetry | SiK 915 MHz, $69 | MAVLink over ELRS | MAVLink over ELRS |
| ESCs | Flycolor Raptor 5, $82 | Flycolor Raptor 5, $82 | generic AM32, $60 |
| Propellers | MS1101, $28 | MS1101, $28 | APC 11×4.5, $18 |
| **Total** | **$786** | **$538** | **$490** |
| **Mass** | **625 g** | **540 g** | **490 g** |
| Availability | **in stock** | **discontinued — Matek EOL** | in stock |

### Why the dearest one won

It is the only one that can be bought. Every wing-format flight controller in the class —
Matek H743-WING, Matek F405-WMN, Matek H743-SLIM, SpeedyBee F405 WING — was out of stock or
discontinued at every US retailer checked.

Build B is the best engineering value in the table and it cannot be ordered, now or later:
**Matek lists the F405-WMN as end-of-life** on their own product page, with no named successor.
It was not a stock gap to wait out. Chasing it would have meant waiting for a board that is
never coming back.

That leaves A against C, and there the $296 buys three things:

- **An H7 instead of an F4.** ArduPilot's F4 builds ship a reduced feature set to fit 1 MB of
  flash. A tiltrotor quadplane is one of the heaviest configurations ArduPilot supports, and
  running it on the smallest supported processor is a constraint that will be discovered late.
- **A board with a known ArduPilot target.** The Pixhawk 6C is the reference platform. The
  SoloGood is an unbranded clone with four reviews averaging 2.2 stars, an unverified PWM count
  and an unstated firmware target. It is the component whose failure is unrecoverable.
- **Telemetry that is not also the RC link.** MAVLink over ELRS works and saves $69, but it puts
  commanded abort — M-07 — on the same radio as manual control. One link, one failure.

**The cost is real and is recorded.** Build A is 135 g heavier, and 135 g of a 1.9 kg aircraft
is 7 % of the budget, spent on avionics rather than battery. That is the price of the decision
and it is not recoverable later.

**The lesson, recorded because it nearly went the other way.** The first version of this trade
treated Build B as the right answer being held up by a restock, and put a stock alert on it. It
was not out of stock; the part was discontinued. *Sold out* and *end-of-life* look identical on
a retailer's page and mean completely different things — one is a delay, the other is a closed
door. Checking the manufacturer rather than the shop took two minutes and turned a waiting
strategy into a decision.

**Not chosen and worth saying why:** cheaper tilt servos. The two rotor-tilt servos carry the
rotors and are the one actuator whose failure drops the aircraft. They are the same AGFRC
B26CLM V2 in all three builds.

## D7 — Hover thrust-to-weight floor { #d7-tw }

**Closed. T/W ≥ 1.8.** Set by control authority. Climb rate does not enter into it.

The intuition that T/W is about *lifting* is wrong. Climb is satisfied long before anything
else: even at T/W 1.6, with half the headroom reserved for attitude, the aircraft still has
2.9 m/s² of vertical acceleration, which is far more than a 2 m landing box ever asks for.

What actually binds is **how much thrust a rotor has left over to argue with a gust.** A rotor
hovering at $T_h$ can push up by $T_{max} - T_h$ and pull down by $T_h - T_{min}$, where
$T_{min}$ is the lowest thrust it can be commanded to and still respond usefully. Those two
numbers are the attitude controller's budget, and they should be equal — if they are not, the
controller saturates in one direction before the other, and it does so in the moment it is
working hardest. Setting them equal:

$$\frac{T}{W} = \frac{2}{1 + f}, \qquad f = T_{min}/T_{max}$$

| Minimum rotor thrust $f$ | Symmetric T/W |
|---|---|
| 0 % (rotor may stop) | 2.00 |
| 5 % | 1.90 |
| **11 %** | **1.80** |
| 15 % | 1.74 |
| 20 % | 1.67 |

A rotor commanded near zero thrust is not a control effector — the motor unloads, the response
goes nonlinear and the ESC is slow off the bottom — so $f = 0$ is not real. An 11 % floor is
honest for this hardware, and it lands on **T/W 1.8**. That the number agrees with common
multirotor practice is a check, not the reason.

**What it demands, and what is available.** 1.8 × 1.9 kg ÷ 3 = **1140 g per rotor**. The
MN3110 on the 11 × 3.7 delivers **1260 g** — 10.5 % margin, and a hardware ceiling of T/W 1.99.
Sizing to 2.0 would have left 0.5 %, i.e. none.

## D5 — Rotor layout { #d5-layout }

**Closed as a relation, open as a dimension. The tail rotor arm is twice the wing rotor arm.**

Two equations fix the loading completely. Vertical equilibrium, $2T_w + T_t = W$, and pitch
trim about the CG, $2T_w x_w = T_t x_t$. Solving:

$$T_w = \frac{W\,x_t}{2(x_t + x_w)}, \qquad T_t = \frac{W\,x_w}{x_t + x_w}$$

All three rotors are the same part, so the aircraft is limited by whichever one is loaded
hardest — and they are equally loaded only when $x_t = 2x_w$. The single rotor balancing two
needs twice the arm.

This is not just tidy. Feeding D7's 1140 g requirement back through it:

| $x_t / x_w$ | Wing rotor | Tail rotor | Hardest rotor needs, at T/W 1.8 |
|---|---|---|---|
| 1.5 | 570 g | 760 g | 1368 g — **exceeds the motor** |
| **2.0** | **633 g** | **633 g** | **1140 g of 1260 available** |
| 2.5 | 679 g | 543 g | 1221 g — 3 % margin |
| 3.0 | 712 g | 475 g | 1282 g — **exceeds the motor** |

The chosen hardware only tolerates $x_t/x_w$ between about **1.7 and 2.8**, and 2.0 is the
middle of that window as well as its optimum. Put the CG one third of the way back from the
wing rotor line to the tail rotor, and everything else follows.

**The spanwise station has a floor, not yet a value.** An 11 inch disk is 140 mm in radius, so
$y_{motor} \geq$ fuselage half-width + 140 mm + a clearance gap — about **220 mm** for a 100 mm
wide fuselage. Below that the discs hit the body.

**What is still open** is the absolute scale. The ratio holds at any size; the length of the
tail boom is a trade between yaw authority (a 0.45 m arm at 20° of tilt gives 0.96 N·m, a
0.65 m arm gives 1.4 N·m) and the pitch inertia and boom mass that a longer tail costs. It
cannot be closed until the fuselage and wing exist, and the yaw *acceleration* that decides
whether it is enough needs the span, which is D8.

---

## Design point

--8<-- "includes/design-point.md"

## Mass budget

--8<-- "includes/mass-budget.md"

---

## Open

Nothing below is decided.

| # | Decision | Blocked by |
|---|---|---|
| D5b | Tail boom length, and with it the absolute rotor stations | Fuselage and wing scale. The 2:1 ratio is already fixed |
| D6 | Tail tilt travel, servo and pivot | D5b, and the yaw inertia, which needs the span |
| D8 | Wing area, span, aspect ratio | A chosen wing loading |
| D9 | Airfoil | Operating Reynolds number, which needs the chord |
| D10 | Battery capacity | Mass budget and a measured cruise efficiency |
| D11 | Rotor download penalty | Rotor position study |
| D12 | Payload release mechanism | — |
| D13 | Test site | Needed before first outdoor flight |
