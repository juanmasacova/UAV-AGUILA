"""
UAV AGUILA - design state and analysis functions.

This module holds everything the project currently KNOWS, and nothing it does not.

Two rules govern this file:

  1. A parameter is `None` until it has been decided or measured. Never a
     placeholder, never a plausible guess. The published site renders `None`
     as "not yet determined", so an empty design reads as an empty design.

  2. Every number published on the documentation site is generated from here.
     Set a value, run `make_tables.py`, and every table and the progress bar
     on the home page update together.

The analysis functions below are complete and correct. They simply return None
when their inputs are not yet known. The method exists before the numbers do -
that is the point.

Juan Martinez - UAV AGUILA
"""

import math

# ----------------------------------------------------------------------------
# Physical constants
# ----------------------------------------------------------------------------
RHO = 1.225          # air density at sea level, kg/m^3
G = 9.81             # gravity, m/s^2
NU = 1.5e-5          # kinematic viscosity of air, m^2/s
IN2M = 0.0254        # inches to metres


# ----------------------------------------------------------------------------
# DECIDED - things that are actually settled
# ----------------------------------------------------------------------------
#: Each entry is a real decision with a real basis. Nothing goes here that has
#: not been chosen deliberately and recorded in docs/program/decision-log.md.
DECIDED = {
    "mission": "Carry one 33 cl beverage can to a commanded point, release it, return",
    "vtol": "Required. Takeoff and landing footprint within 2 m",
    "configuration": "Fixed wing, tilting rotors - REV 1, layout study open",
    "n_rotors_decided": "Three - two on the wing, one at the tail",
    "autonomy": "Waypoint autonomy - operator uploads a mission, aircraft flies it",
    "drop_accuracy": "3 m from the commanded point; 5 m acceptable threshold",
    "programme": "Five capability blocks - hover, hover delivery, wing-borne, transition, range",
    "design_point": "Sized for the full 4 km mission from the start; blocks are a test strategy",
    "range_form": "4 km of flight distance, flown as a circuit within visual line of sight",
    "manufacture": "UNC Charlotte Fab Lab - laser cutting, CNC, 3D printing. Not print-only",
    "sourcing": "Components orderable from consumer retail, or already owned",
    "fpv": "No onboard video in Block 1",
    "donor_policy": "The existing 5-inch FPV quad is not disassembled",
    "yaw_effector": "Tail rotor tilts sideways for yaw; wing rotors are pitch/roll only",
    "mtow_ceiling": "1.9 kg design ceiling - expected ~1.7 kg; any margin becomes speed or power, never mass",
    "motor": "T-MOTOR MN3110 KV780, three off - 80 g, 71 mOhm, full published thrust table",
    "propeller": "11 x 4.2 - T-MOTOR MS1101 polymer/CF, rated to 11,000 RPM",
    "esc": "Flycolor Raptor 5 G071 35 A 3-6S, three off, one 470 uF 35 V cap each",
    "battery_cells": "6S - packs already owned. KV780 on 6S overspeeds an 11 in prop, so the "
                     "autopilot output is capped at 9,000 RPM; verify on the stand before first hover",
    "avionics": "Pixhawk 6C + PM02 V3 + Micro M10 GNSS + Matek servo BEC - bought on availability, not cost",
    "servo_count": "Seven - two rotor tilt, one tail yaw tilt, two aileron, one elevator, one release",
}

#: Payload is the one hard physical number the mission gives us for free.
PAYLOAD = {
    "can_full_g": 385,      # 33 cl can measured at 370 g; 385 g carries US 12 oz margin
    "carrier_g": None,      # release mechanism - not designed yet
}


# ----------------------------------------------------------------------------
# PARAMETERS - None until decided or measured
# ----------------------------------------------------------------------------
#: Set a value here only when it comes from an analysis you have run or a
#: measurement you have taken. Everything downstream updates automatically.
PARAMS = {
    # --- Geometry ---
    "S":            None,   # wing area, m^2
    "AR":           None,   # aspect ratio
    "y_motor":      None,   # wing rotor spanwise station, m
    "x_wing_rotor": None,   # wing rotor longitudinal arm AHEAD of CG, m
    "x_tail_rotor": None,   # tail rotor arm BEHIND CG, m - see equal_load_tail_arm()
    "tail_tilt_max_deg": None,  # tail rotor's sideways yaw-tilt travel, deg - mechanism not built yet
    "prop_in":      11,     # DECIDED: 11 in - MS1101. The 10 in needed ~10,250 RPM for T/W 1.8,
                            # which is APC's published ceiling for a 10 in multirotor prop
    "n_rotors":     3,      # DECIDED: three rotors
    "rotor_offset": None,   # rotor disk offset ahead of the wing LE, m - sets download

    # --- Mass ---
    "MTOW":         1.9,    # kg - DECIDED design ceiling; expected ~1.7, margin becomes speed or power

    # --- Aerodynamics ---
    "CL_max":       None,   # depends on airfoil - not selected
    "LD_cruise":    None,   # depends on configuration detail - not estimated
    "V_cruise":     None,   # m/s
    "download_frac": None,  # rotor download as a fraction of hover thrust - Study 04

    # --- Propulsion / energy ---
    "figure_of_merit": 0.494,  # KEPT: calibrated in Rev 0, configuration-independent
    "eta_prop":        None,
    "eta_elec":        None,
    "batt_cells":      6,      # DECIDED: 6S, packs already owned
    "batt_mAh":        None,
    "batt_dod":        None,

    # --- Requirement thresholds (provisional until sizing) ---
    "TW_min":        1.8,   # DECIDED: hover thrust-to-weight floor. Set by control authority,
                            # not by climb rate - see symmetric_authority_TW()
    "WL_max":        None,  # wing loading ceiling, kg/m^2
    "mission_km":    4.0,   # DECIDED: total flight distance, not radius
}


def known(*names):
    """True only if every named parameter has a value."""
    return all(PARAMS.get(n) is not None for n in names)


# ----------------------------------------------------------------------------
# MILESTONES - drives the progress bar on the home page
# ----------------------------------------------------------------------------
#: `short` is the label on the home-page progress bar (kept brief so the steps do not
#: collide); `label` is the full name used in the stage table; `note` is the exit criteria.
#: Flip `done` to True only when a stage's work is genuinely finished. A progress bar that
#: always reads full is worth nothing.
MILESTONES = [
    {
        "id": "mission",
        "short": "Mission",
        "label": "Mission defined",
        "done": True,
        "note": "Payload, VTOL, waypoint autonomy, manufacturing and sourcing constraints all set.",
    },
    {
        "id": "configuration",
        "short": "Config",
        "label": "Configuration chosen",
        "done": True,
        "note": "Tilt-wing bicopter, straight wing, two motors. Trade study run and overruled deliberately.",
    },
    {
        "id": "sizing",
        "short": "Sizing",
        "label": "Preliminary sizing",
        "done": False,
        "note": "Mass budget, wing area, span, power. Nothing about the aircraft's size is decided yet.",
    },
    {
        "id": "aero",
        "short": "Aero",
        "label": "Aerodynamic design",
        "done": False,
        "note": "Airfoil selection at the operating Reynolds number, control surface sizing, washout.",
    },
    {
        "id": "structure",
        "short": "Structure",
        "label": "Structural design",
        "done": False,
        "note": "Wing pivot load path first - it gates everything else. Then spar, segmentation, joints.",
    },
    {
        "id": "components",
        "short": "Parts",
        "label": "Components selected",
        "done": False,
        "note": "Motors, propellers, battery, autopilot. Verified on a thrust stand, not from listings.",
    },
    {
        "id": "cad",
        "short": "CAD",
        "label": "CAD complete",
        "done": False,
        "note": "Every part modelled and confirmed to fit the 256 mm build volume.",
    },
    {
        "id": "built",
        "short": "Built",
        "label": "Built",
        "done": False,
        "note": "Printed, assembled, wired, balanced. Measured masses replace every estimate.",
    },
    {
        "id": "flown",
        "short": "Flown",
        "label": "Flown",
        "done": False,
        "note": "Hover, transition, then the full waypoint-and-drop mission.",
    },
]


def progress():
    """Return (completed, total, percent)."""
    total = len(MILESTONES)
    done = sum(1 for m in MILESTONES if m["done"])
    return done, total, round(done / total * 100)


# ----------------------------------------------------------------------------
# Geometry
# ----------------------------------------------------------------------------
def span():
    """Wing span, m. Requires S and AR."""
    if not known("S", "AR"):
        return None
    return math.sqrt(PARAMS["AR"] * PARAMS["S"])


def chord():
    """Mean aerodynamic chord, m."""
    b = span()
    return None if b is None else PARAMS["S"] / b


def disk_area(prop_in=None, n=None):
    """Total rotor disk area, m^2."""
    prop_in = PARAMS["prop_in"] if prop_in is None else prop_in
    n = PARAMS["n_rotors"] if n is None else n
    if prop_in is None or n is None:
        return None
    return n * math.pi * (prop_in * IN2M / 2) ** 2


def reynolds():
    """Chord Reynolds number at cruise."""
    c = chord()
    if c is None or PARAMS["V_cruise"] is None:
        return None
    return PARAMS["V_cruise"] * c / NU


# ----------------------------------------------------------------------------
# Aerodynamics
# ----------------------------------------------------------------------------
def wing_loading(m=None):
    """Wing loading, kg/m^2."""
    m = PARAMS["MTOW"] if m is None else m
    if m is None or PARAMS["S"] is None:
        return None
    return m / PARAMS["S"]


def stall_speed(m=None):
    """Stall speed, m/s."""
    m = PARAMS["MTOW"] if m is None else m
    if m is None or not known("S", "CL_max"):
        return None
    return math.sqrt(2 * m * G / (RHO * PARAMS["S"] * PARAMS["CL_max"]))


def cruise_power(m=None):
    """Electrical power required in cruise, W."""
    m = PARAMS["MTOW"] if m is None else m
    if m is None or not known("V_cruise", "LD_cruise", "eta_prop", "eta_elec"):
        return None
    P_aero = (m * G / PARAMS["LD_cruise"]) * PARAMS["V_cruise"]
    return P_aero / (PARAMS["eta_prop"] * PARAMS["eta_elec"])


# ----------------------------------------------------------------------------
# Rotor / hover
# ----------------------------------------------------------------------------
def induced_velocity(m=None, prop_in=None, n=None):
    """Rotor slipstream velocity at hover thrust, m/s (momentum theory).

    Governs how much of the wing stays attached during a tilt-wing transition.
    Larger rotors give LOWER induced velocity - efficient in hover, worse in
    transition. That tension is real regardless of what size is eventually chosen.
    """
    m = PARAMS["MTOW"] if m is None else m
    A = disk_area(prop_in, n)
    if m is None or A is None:
        return None
    return math.sqrt(m * G / (2 * RHO * A))


def hover_power(m=None, prop_in=None, n=None):
    """Electrical power to hover, W."""
    m = PARAMS["MTOW"] if m is None else m
    A = disk_area(prop_in, n)
    if m is None or A is None or PARAMS["figure_of_merit"] is None:
        return None
    P_ideal = (m * G) ** 1.5 / math.sqrt(2 * RHO * A)
    return P_ideal / PARAMS["figure_of_merit"]


def washed_span_fraction(prop_in=None, n=None):
    """Fraction of the span immersed in propeller slipstream."""
    prop_in = PARAMS["prop_in"] if prop_in is None else prop_in
    n = PARAMS["n_rotors"] if n is None else n
    b = span()
    if prop_in is None or n is None or b is None:
        return None
    return n * prop_in * IN2M / b


def thrust_per_motor_g(m=None):
    """Required static thrust per motor, grams."""
    m = PARAMS["MTOW"] if m is None else m
    if m is None or PARAMS["TW_min"] is None:
        return None
    return m * PARAMS["TW_min"] * 1000 / PARAMS["n_rotors"]


# ----------------------------------------------------------------------------
# Transition
# ----------------------------------------------------------------------------
def effective_aoa(tilt_deg, V, w=None):
    """Wing angle of attack during transition, degrees.

    Pass `w` explicitly to explore the envelope before the aircraft is sized.
    With w=0 this returns the geometric (unblown) angle, which is simply the
    tilt angle - that part needs no design decisions at all.
    """
    if w is None:
        w = induced_velocity()
        if w is None:
            return None
    th = math.radians(tilt_deg)
    return math.degrees(math.atan2(V * math.sin(th), V * math.cos(th) + w))


# ----------------------------------------------------------------------------
# Hover control authority
# ----------------------------------------------------------------------------
def yaw_inertia(m=None):
    """Estimated yaw moment of inertia in hover, kg.m^2.

    Slender-body estimate. Replace with a measured bifilar-pendulum value once
    the aircraft exists - this is the weakest input in the whole DR-09 chain.
    """
    m = PARAMS["MTOW"] if m is None else m
    b = span()
    if m is None or b is None:
        return None
    return m * (b / 2) ** 2 / 3 + 0.05


def yaw_couple_tail_tilt(m=None, tilt_deg=None, x=None):
    """Yaw couple from tilting the tail rotor sideways, N.m.

    Superseded the Rev 0 approach (differential tilt of the two wing rotors),
    which cannot isolate yaw from the pitch/roll thrust allocation on an odd
    rotor count. The tail rotor sits off the yaw axis at x_tail_rotor and does
    nothing else, so its sideways tilt is a dedicated, decoupled effector.
    """
    m = PARAMS["MTOW"] if m is None else m
    tilt_deg = PARAMS["tail_tilt_max_deg"] if tilt_deg is None else tilt_deg
    x = PARAMS["x_tail_rotor"] if x is None else x
    if m is None or tilt_deg is None or x is None:
        return None
    T_tail = m * G / PARAMS["n_rotors"]
    return T_tail * math.sin(math.radians(tilt_deg)) * x


def symmetric_authority_TW(floor_frac):
    """Hover T/W at which a rotor's upward and downward thrust headroom are equal.

    A rotor hovering at T_h can push up by (T_max - T_h) and pull down by
    (T_h - T_min), where T_min = floor_frac * T_max is the lowest thrust the
    rotor can be commanded to and still respond usefully. Setting those equal
    gives T_h = T_max (1 + floor_frac) / 2, so T/W = 2 / (1 + floor_frac).

    Below this the aircraft runs out of UP authority first; above it, DOWN.
    Either way the attitude controller saturates asymmetrically, which is the
    thing that actually bites in a gust, so this is the floor worth hitting.
    Climb rate does not set the requirement - it is satisfied long before.
    """
    return 2 / (1 + floor_frac)


def rotor_load_split(x_wing=None, x_tail=None, m=None):
    """Hover thrust carried by ONE wing rotor and by the tail rotor, N.

    Two equations, two unknowns: vertical equilibrium 2*Tw + Tt = W, and pitch
    trim about the CG 2*Tw*x_wing = Tt*x_tail. Arms are positive distances,
    wing rotors ahead of the CG and the tail rotor behind it.

    The rotors are identical, so the aircraft is limited by whichever one is
    loaded hardest. They are equally loaded only when x_tail = 2 * x_wing.
    """
    m = PARAMS["MTOW"] if m is None else m
    x_wing = PARAMS["x_wing_rotor"] if x_wing is None else x_wing
    x_tail = PARAMS["x_tail_rotor"] if x_tail is None else x_tail
    if m is None or x_wing is None or x_tail is None:
        return None
    W = m * G
    return (W * x_tail / (2 * (x_tail + x_wing)),
            W * x_wing / (x_tail + x_wing))


def equal_load_tail_arm(x_wing):
    """Tail rotor arm that loads all three rotors equally, m.

    Falls straight out of rotor_load_split: two rotors on one side of the CG
    balancing one on the other means the single rotor needs twice the arm.
    """
    return None if x_wing is None else 2 * x_wing


def yaw_accel_deg_s2(couple, m=None):
    """Convert a yaw couple to angular acceleration, deg/s^2."""
    I = yaw_inertia(m)
    if couple is None or I is None:
        return None
    return couple / I * 180 / math.pi


# ----------------------------------------------------------------------------
# Energy
# ----------------------------------------------------------------------------
def battery_Wh():
    """Nominal battery energy, Wh."""
    if not known("batt_cells", "batt_mAh"):
        return None
    return PARAMS["batt_cells"] * 3.7 * PARAMS["batt_mAh"] / 1000


def usable_Wh():
    """Usable battery energy at the design depth of discharge, Wh."""
    E = battery_Wh()
    if E is None or PARAMS["batt_dod"] is None:
        return None
    return E * PARAMS["batt_dod"]


def endurance_min(hover_s=50):
    """Cruise endurance after a hover/transition allowance, minutes."""
    E, Ph, Pc = usable_Wh(), hover_power(), cruise_power()
    if None in (E, Ph, Pc):
        return None
    return (E - Ph * hover_s / 3600) / Pc * 60


def range_km(hover_s=50):
    """Still-air range, km."""
    t = endurance_min(hover_s)
    if t is None or PARAMS["V_cruise"] is None:
        return None
    return t * 60 * PARAMS["V_cruise"] / 1000


# ----------------------------------------------------------------------------
# Mass model
# ----------------------------------------------------------------------------
#: Add an entry only when you have a real basis for it - a measured part, a
#: catalogue mass for a component you have actually selected, or an analysis
#: you have run. An empty mass budget is an honest mass budget.
#:
#: Everything below is a CATALOGUE mass for a component that has been selected.
#: Not one of them has been on a scale yet. Structure, battery, wiring and the
#: payload are not here, because none of them has been chosen or designed.
MASS_ITEMS = {
    "Motors, MN3110 KV780 x3":            0.240,  # 80 g each, bare - leads to be trimmed
    # MS1101: T-MOTOR's page says 10 g per blade, GetFPV's says 82 g per pair. A 4x
    # disagreement between two catalogues is not a trustworthy number, so the heavier
    # reading is carried until a scale settles it. See the propulsion decision.
    "Propellers, MS1101 11x4.2 x3":       0.123,
    "Prop adapter, M6 CCW":               0.005,
    "ESCs, Flycolor Raptor 5 35 A x3":    0.0195,
    "Capacitors, 470 uF 35 V x3":         0.006,
    "Flight controller, Pixhawk 6C":      0.035,
    "Power module, PM02 V3":              0.020,
    "GNSS and compass, Micro M10":        0.015,
    "Servo BEC, Matek servo PDB":         0.015,
    "Tilt servos, AGFRC B26CLM V2 x2":    0.052,
    "Control servos, JX PDI-1181MG x4":   0.072,
    "Telemetry radio, air side":          0.020,
    "Receiver, RadioMaster RP3":          0.002,
}


def mass_total():
    """Sum of the mass budget, kg, or None if it is empty."""
    return sum(MASS_ITEMS.values()) if MASS_ITEMS else None
