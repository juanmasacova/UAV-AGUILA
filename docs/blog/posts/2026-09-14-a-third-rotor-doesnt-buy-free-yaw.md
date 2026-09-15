---
date: 2026-09-14
categories: [Control]
---

# A third rotor doesn't buy you free yaw

Three rotors felt like it should be enough to get pitch, roll and yaw for free. Two of them
sit on the wing and can push against each other for pitch and roll. Surely spinning them a
little differently gets you yaw too, the way a quadcopter does it.

It doesn't, and the reason is worth keeping.

<!-- more -->

A quadcopter yaws by speeding up one diagonal pair and slowing the other. It can do that
cleanly because the four rotors split evenly, two spinning each way — so a yaw command changes
the *balance* of reaction torque without touching total thrust or the pitch/roll balance at all.

Three rotors can't split evenly. Two spin one way, one spins the other, and there's no RPM
change you can make to any of them that shifts net reaction torque without also nudging the
thrust that pitch and roll are relying on. Yaw stops being an independent knob and turns into a
coupled term in the same allocation problem as everything else — and whatever bandwidth you get
is however fast the motors can spool up, not however fast a control loop can compute.

## The fix is old and it isn't mine

Small hobby tricopters solved exactly this problem over a decade ago, and the fix is
mechanical, not electrical: the tail rotor doesn't do anything else, so give it its own job.
Tilt it sideways — not up and down for transition, that's still the wing rotors' job — and
its thrust vector picks up a small lateral component. Applied at the tail, well behind the
CG, that sideways sliver of thrust is a moment arm away from a real yaw torque, and it costs
the wing rotors nothing.

That's now the plan for AGUILA: **the tail rotor tilts sideways for yaw; the wing rotors are
pitch and roll only.** Logged as an amendment to C-02.

## Why a small angle is already enough

Nothing about the airframe is sized yet, so there's no real number to publish here — but the
*shape* of the answer doesn't need one. Yaw torque is just tail thrust times the sine of the
tilt angle times the tail's moment arm, so it's worth plotting per newton of tail thrust,
independent of how heavy the aircraft turns out to be:

<figure class="viz-fig" markdown="0">
<svg class="viz" viewBox="0 0 760 380" width="100%" role="img"
     aria-label="Yaw moment per newton of tail rotor thrust against tail tilt angle, for two representative tail moment arms. At a 0.15 metre arm the curve reaches about 0.075 newton metres per newton at 30 degrees. At a 0.35 metre arm it reaches about 0.175 at the same angle. Both curves are nearly straight up to 20 degrees.">
  <g class="grid-group">
    <line class="grid" x1="78" y1="252.5" x2="700" y2="252.5"/><text class="tick" x="68" y="256.5" text-anchor="end">0.05</text>
    <line class="grid" x1="78" y1="177.0" x2="700" y2="177.0"/><text class="tick" x="68" y="181.0" text-anchor="end">0.10</text>
    <line class="grid" x1="78" y1="101.5" x2="700" y2="101.5"/><text class="tick" x="68" y="105.5" text-anchor="end">0.15</text>
    <line class="grid" x1="78" y1="26.0" x2="700" y2="26.0"/><text class="tick" x="68" y="30.0" text-anchor="end">0.20</text>
    <text class="tick" x="78.0" y="348" text-anchor="middle">0</text>
    <text class="tick" x="181.7" y="348" text-anchor="middle">5</text>
    <text class="tick" x="285.3" y="348" text-anchor="middle">10</text>
    <text class="tick" x="389.0" y="348" text-anchor="middle">15</text>
    <text class="tick" x="492.7" y="348" text-anchor="middle">20</text>
    <text class="tick" x="596.3" y="348" text-anchor="middle">25</text>
    <text class="tick" x="700.0" y="348" text-anchor="middle">30</text>
  </g>

  <line class="cross-rule" x1="492.7" y1="26" x2="492.7" y2="328"/>
  <text class="cross-label" x="500.7" y="39">typical servo throw, ~20°</text>

  <path class="s2" d="M 78.0 328.0 L 98.7 318.8 L 119.5 309.6 L 140.2 300.3 L 160.9 291.1 L 181.7 281.9 L 202.4 272.8 L 223.1 263.6 L 243.9 254.4 L 264.6 245.3 L 285.3 236.2 L 306.1 227.2 L 326.8 218.1 L 347.5 209.1 L 368.3 200.1 L 389.0 191.2 L 409.7 182.3 L 430.5 173.5 L 451.2 164.7 L 471.9 155.9 L 492.7 147.2 L 513.4 138.6 L 534.1 130.0 L 554.9 121.5 L 575.6 113.0 L 596.3 104.6 L 617.1 96.3 L 637.8 88.1 L 658.5 79.9 L 679.3 71.8 L 700.0 63.8" fill="none"/>
  <path class="s1" d="M 78.0 328.0 L 98.7 324.0 L 119.5 320.1 L 140.2 316.1 L 160.9 312.2 L 181.7 308.3 L 202.4 304.3 L 223.1 300.4 L 243.9 296.5 L 264.6 292.6 L 285.3 288.7 L 306.1 284.8 L 326.8 280.9 L 347.5 277.0 L 368.3 273.2 L 389.0 269.4 L 409.7 265.6 L 430.5 261.8 L 451.2 258.0 L 471.9 254.3 L 492.7 250.5 L 513.4 246.8 L 534.1 243.2 L 554.9 239.5 L 575.6 235.9 L 596.3 232.3 L 617.1 228.7 L 637.8 225.2 L 658.5 221.7 L 679.3 218.2 L 700.0 214.8" fill="none"/>

  <circle class="dot-ring" cx="492.7" cy="147.2" r="7"/>
  <circle class="dot" cx="492.7" cy="147.2" r="4.5"/>
  <circle class="dot-ring" cx="492.7" cy="250.5" r="7"/>
  <circle class="dot" cx="492.7" cy="250.5" r="4.5"/>

  <text class="lab s2t" x="710" y="63.8">0.35 m arm</text>
  <text class="lab s1t" x="710" y="214.8">0.15 m arm</text>

  <text class="axis" x="78" y="372">tail rotor tilt angle [deg]</text>
  <text class="axis" x="12" y="16">yaw moment [N·m per N of tail thrust]</text>
</svg>
<figcaption>Yaw moment per newton of tail thrust, against tilt angle, for two representative tail
moment arms. Neither arm length nor the actual tail thrust is decided yet — this shows how the
mechanism scales, not what the aircraft will produce.</figcaption>
</figure>

Two things fall out of it. First, arm length matters roughly twice as much as tilt angle over
the range a small servo can actually deliver — a longer tail boom is a cheaper way to buy yaw
authority than fighting for more tilt travel. Second, the curve is close to linear out past
20°, so there's no awkward regime where a servo's usable range buys you disproportionately
little; whatever throw the mechanism ends up with, the tilt-to-torque relationship stays
predictable.

## Lesson

The instinct that "one more rotor should be one more free degree of control" doesn't
generalize past four — it works for a quad because the count happens to split evenly, not
because more rotors is inherently more authority. Worth checking that kind of coincidence
before leaning on it again.

The next real number here is the tail moment arm, once there's a frame to measure it on.
