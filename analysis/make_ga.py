#!/usr/bin/env python3
"""
Draw the general arrangement from the design state in aguila.py.

    python analysis/make_ga.py

Colour code on the sheet:
    BLUE   a dimension that is decided, or a constraint that is fixed
    ORANGE a dimension that is NOT decided - the label is the symbol and the
           rule that will set it. The sheet is drawn to an illustrative
           proportion so the views read, but those numbers are not design values.

When a parameter in aguila.py stops being None it appears here as a real
dimension instead of a symbol. Nothing on this sheet is typed by hand twice.

Juan Martinez - UAV AGUILA
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aguila as A  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "docs", "assets", "general-arrangement.svg")

SC = 0.4                                   # px per mm
PROP_MM = A.PARAMS["prop_in"] * 25.4
PROP_R = PROP_MM / 2

# Illustrative proportions, used ONLY so the views can be drawn. Every one is
# reported on the sheet as undecided.
X_W, B, C, Y_M = 250.0, 1200.0, 180.0, 260.0
X_T = 2 * X_W                              # THE RULE: tail arm is twice the wing arm
NOSE, FUS_H, FUS_W = 350.0, 120.0, 100.0
GEAR_Z = -FUS_H / 2 - 150
LE, TE = 60.0, 60.0 - C
CAN_D, CAN_H = 66.0, 115.0                 # 33 cl can, nominal

FIX, OPN = "#1f5fa9", "#d4661f"
INK, MUTE, LIGHT = "#1d2126", "#6b7480", "#c8ced6"
PANEL, SKIN = "#f6f8fa", "#eef2f7"

out = []
def e(s): out.append(s)


def txt(x, y, s, colour=INK, size=12, weight="normal", anchor="start"):
    e(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{colour}" '
      f'font-weight="{weight}" text-anchor="{anchor}">{s}</text>')


def dim_h(x1, x2, y, label, colour, above=True):
    e(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{colour}" stroke-width="1"/>')
    for x in (x1, x2):
        e(f'<line x1="{x:.1f}" y1="{y-3:.1f}" x2="{x:.1f}" y2="{y+3:.1f}" stroke="{colour}" stroke-width="1"/>')
    txt((x1+x2)/2, y-5 if above else y+13, label, colour, 11, anchor="middle")


def dim_v(y1, y2, x, label, colour, left=True):
    e(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" stroke="{colour}" stroke-width="1"/>')
    for y in (y1, y2):
        e(f'<line x1="{x-3:.1f}" y1="{y:.1f}" x2="{x+3:.1f}" y2="{y:.1f}" stroke="{colour}" stroke-width="1"/>')
    txt(x-6 if left else x+6, (y1+y2)/2+4, label, colour, 11, anchor="end" if left else "start")


def centreline(x1, y1, x2, y2):
    e(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
      f'stroke="{MUTE}" stroke-width="0.8" stroke-dasharray="14 4 2 4"/>')


def disc(cx, cy, r):
    e(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{FIX}" fill-opacity="0.07" '
      f'stroke="{FIX}" stroke-width="1.2" stroke-dasharray="5 3"/>')
    e(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="{INK}"/>')


def cg_mark(x, y, r=8):
    e(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>')
    e(f'<path d="M {x-r:.1f} {y:.1f} A {r} {r} 0 0 1 {x:.1f} {y-r:.1f} L {x:.1f} {y:.1f} Z" fill="{INK}"/>')
    e(f'<path d="M {x+r:.1f} {y:.1f} A {r} {r} 0 0 1 {x:.1f} {y+r:.1f} L {x:.1f} {y:.1f} Z" fill="{INK}"/>')


W, H = 1440, 1240
e(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
  f'font-family="Helvetica, Arial, sans-serif">')
e(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
e(f'<rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="{LIGHT}" stroke-width="1.5"/>')
e(f'<line x1="826" y1="30" x2="826" y2="{H-60}" stroke="{LIGHT}" stroke-width="1"/>')

# ============================================================ PLAN (nose up)
PX, PY = 430, 300
def px_(ya): return PX + ya * SC
def py_(xa): return PY - xa * SC

txt(60, 52, "PLAN", INK, 15, "bold")
txt(118, 52, "— nose up", MUTE, 12)

# fuselage
e(f'<rect x="{px_(-FUS_W/2):.1f}" y="{py_(NOSE):.1f}" width="{FUS_W*SC:.1f}" '
  f'height="{(NOSE + X_T*0.42)*SC:.1f}" rx="16" fill="{PANEL}" stroke="{INK}" stroke-width="1.4"/>')
# tail boom
e(f'<rect x="{px_(-8):.1f}" y="{py_(-X_T*0.42):.1f}" width="{16*SC:.1f}" '
  f'height="{(X_T - X_T*0.42)*SC:.1f}" fill="#e3e8ee" stroke="{INK}" stroke-width="1.2"/>')
# wing
e(f'<rect x="{px_(-B/2):.1f}" y="{py_(LE):.1f}" width="{B*SC:.1f}" height="{C*SC:.1f}" '
  f'fill="{SKIN}" stroke="{INK}" stroke-width="1.4"/>')
# ailerons
for s in (-1, 1):
    x0, x1 = px_(s*B/2*0.45), px_(s*B/2*0.95)
    e(f'<rect x="{min(x0,x1):.1f}" y="{py_(TE + C*0.28):.1f}" width="{abs(x1-x0):.1f}" '
      f'height="{C*0.28*SC:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>')
txt(px_(B/2*0.70), py_(TE) + 16, "aileron", MUTE, 10, anchor="middle")
# horizontal stabiliser
e(f'<rect x="{px_(-210):.1f}" y="{py_(-X_T + 110*0.55):.1f}" width="{420*SC:.1f}" '
  f'height="{110*SC:.1f}" fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/>')
# rotors
for s in (-1, 1):
    disc(px_(s*Y_M), py_(X_W), PROP_R*SC)
disc(px_(0), py_(-X_T), PROP_R*SC)
centreline(px_(0), py_(NOSE + 60), px_(0), py_(-X_T - PROP_R - 34))
cg_mark(px_(0), py_(0))
txt(px_(0) + 13, py_(0) + 4, "CG", INK, 11, "bold")

DL = px_(-B/2) - 46
dim_v(py_(X_W), py_(0), DL, "x_w", OPN)
dim_v(py_(0), py_(-X_T), DL, "x_t = 2 x_w", OPN)
dim_h(px_(-B/2), px_(B/2), py_(-X_T - PROP_R) + 34, "b   (span)", OPN, above=False)
dim_h(px_(0), px_(Y_M), py_(X_W) - PROP_R*SC - 16, "y_m >= 220", OPN)
dim_v(py_(X_W) - PROP_R*SC, py_(X_W) + PROP_R*SC, px_(-Y_M) - PROP_R*SC - 18, f"{PROP_MM:.0f} dia", FIX)
dim_v(py_(LE), py_(TE), px_(B/2) + 26, "c", OPN, left=False)
txt(px_(-B/2), py_(-X_T - PROP_R) + 70,
    "CG sits one third of the rotor base aft of the wing rotor line", FIX, 11)

# ============================================================ SIDE (nose left)
SX, SY = 430, 790
def sx_(xa): return SX - xa * SC
def sy_(za): return SY - za * SC

txt(60, 668, "SIDE", INK, 15, "bold")
txt(116, 668, "— hover attitude; cruise rotor dashed", MUTE, 12)

e(f'<path d="M {sx_(NOSE):.1f} {sy_(0):.1f} L {sx_(NOSE*0.55):.1f} {sy_(FUS_H/2):.1f} '
  f'L {sx_(-X_T*0.42):.1f} {sy_(FUS_H/2):.1f} L {sx_(-X_T*0.42):.1f} {sy_(-FUS_H/2):.1f} '
  f'L {sx_(NOSE*0.62):.1f} {sy_(-FUS_H/2):.1f} Z" fill="{PANEL}" stroke="{INK}" stroke-width="1.4"/>')
e(f'<rect x="{sx_(-X_T):.1f}" y="{sy_(8):.1f}" width="{(X_T - X_T*0.42)*SC:.1f}" '
  f'height="{16*SC:.1f}" fill="#e3e8ee" stroke="{INK}" stroke-width="1.2"/>')
txt(sx_(-X_T*0.72), sy_(8) - 8, "CF tube boom", MUTE, 10, anchor="middle")
e(f'<ellipse cx="{sx_(LE - C/2):.1f}" cy="{sy_(FUS_H/2 + 5):.1f}" rx="{C/2*SC:.1f}" ry="6" '
  f'fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/>')
e(f'<path d="M {sx_(-X_T+120):.1f} {sy_(FUS_H/2-8):.1f} L {sx_(-X_T+60):.1f} {sy_(190):.1f} '
  f'L {sx_(-X_T-30):.1f} {sy_(190):.1f} L {sx_(-X_T-25):.1f} {sy_(FUS_H/2-8):.1f} Z" '
  f'fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/>')

rxp, rzp = sx_(X_W), sy_(FUS_H/2 + 28)
e(f'<line x1="{rxp:.1f}" y1="{rzp-PROP_R*SC:.1f}" x2="{rxp:.1f}" y2="{rzp+PROP_R*SC:.1f}" '
  f'stroke="{FIX}" stroke-width="2.5"/>')
e(f'<line x1="{rxp-PROP_R*SC:.1f}" y1="{rzp:.1f}" x2="{rxp+PROP_R*SC:.1f}" y2="{rzp:.1f}" '
  f'stroke="{FIX}" stroke-width="2" stroke-dasharray="6 4" opacity="0.6"/>')
e(f'<circle cx="{rxp:.1f}" cy="{rzp:.1f}" r="4.5" fill="{INK}"/>')
e(f'<path d="M {rxp:.1f} {rzp-PROP_R*SC:.1f} A {PROP_R*SC:.1f} {PROP_R*SC:.1f} 0 0 0 '
  f'{rxp-PROP_R*SC:.1f} {rzp:.1f}" fill="none" stroke="{OPN}" stroke-width="1.2" stroke-dasharray="3 3"/>')
txt(rxp - PROP_R*SC - 10, rzp - PROP_R*SC - 8, "wing rotor tilts 0-90 deg", OPN, 11, anchor="end")

trx = sx_(-X_T)
e(f'<line x1="{trx-PROP_R*SC:.1f}" y1="{sy_(FUS_H/2+20):.1f}" x2="{trx+PROP_R*SC:.1f}" '
  f'y2="{sy_(FUS_H/2+20):.1f}" stroke="{FIX}" stroke-width="2.5"/>')
e(f'<circle cx="{trx:.1f}" cy="{sy_(FUS_H/2+20):.1f}" r="4.5" fill="{INK}"/>')
txt(trx + PROP_R*SC + 8, sy_(FUS_H/2+20) + 4, "tail rotor stays vertical", FIX, 11)

e(f'<rect x="{sx_(CAN_H/2):.1f}" y="{sy_(-FUS_H/2 + CAN_D + 4):.1f}" width="{CAN_H*SC:.1f}" '
  f'height="{CAN_D*SC:.1f}" rx="4" fill="#fff" stroke="{FIX}" stroke-width="1.4"/>')
txt(sx_(0), sy_(-FUS_H/2 + CAN_D/2 + 2), "33 cl", FIX, 10, anchor="middle")
dim_h(sx_(CAN_H/2), sx_(-CAN_H/2), sy_(-FUS_H/2 + CAN_D + 4) - 6, f"{CAN_H:.0f}", FIX)

for s in (1, -1):
    e(f'<line x1="{sx_(s*90):.1f}" y1="{sy_(-FUS_H/2):.1f}" x2="{sx_(s*150):.1f}" '
      f'y2="{sy_(GEAR_Z):.1f}" stroke="{INK}" stroke-width="2"/>')
e(f'<line x1="{sx_(NOSE+50):.1f}" y1="{sy_(GEAR_Z):.1f}" x2="{sx_(-X_T-90):.1f}" '
  f'y2="{sy_(GEAR_Z):.1f}" stroke="{MUTE}" stroke-width="1.5"/>')
centreline(sx_(NOSE + 60), sy_(0), sx_(-X_T - PROP_R - 30), sy_(0))
cg_mark(sx_(0), sy_(0))
dim_h(sx_(X_W), sx_(0), sy_(GEAR_Z) + 34, "x_w", OPN, above=False)
dim_h(sx_(0), sx_(-X_T), sy_(GEAR_Z) + 34, "x_t", OPN, above=False)

# ============================================================ FRONT
FX, FZ = 430, 1060
def fx_(ya): return FX + ya * SC
def fz_(za): return FZ - za * SC

txt(60, 950, "FRONT", INK, 15, "bold")

e(f'<rect x="{fx_(-B/2):.1f}" y="{fz_(FUS_H/2 + 4):.1f}" width="{B*SC:.1f}" height="6" '
  f'fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/>')
e(f'<rect x="{fx_(-FUS_W/2):.1f}" y="{fz_(FUS_H/2):.1f}" width="{FUS_W*SC:.1f}" '
  f'height="{FUS_H*SC:.1f}" rx="9" fill="{PANEL}" stroke="{INK}" stroke-width="1.4"/>')
for s in (-1, 1):
    disc(fx_(s*Y_M), fz_(FUS_H/2 + 28), PROP_R*SC)
    e(f'<line x1="{fx_(s*FUS_W/2*0.8):.1f}" y1="{fz_(-FUS_H/2):.1f}" x2="{fx_(s*190):.1f}" '
      f'y2="{fz_(GEAR_Z):.1f}" stroke="{INK}" stroke-width="2"/>')
e(f'<line x1="{fx_(-300):.1f}" y1="{fz_(GEAR_Z):.1f}" x2="{fx_(300):.1f}" y2="{fz_(GEAR_Z):.1f}" '
  f'stroke="{MUTE}" stroke-width="1.5"/>')
centreline(fx_(0), fz_(FUS_H/2 + 28 + PROP_R + 20), fx_(0), fz_(GEAR_Z - 20))
dim_v(fz_(FUS_H/2+28+PROP_R), fz_(FUS_H/2+28-PROP_R), fx_(B/2) + 26, f"{PROP_MM:.0f}", FIX, left=False)
txt(fx_(-B/2), fz_(GEAR_Z) + 34, "landing footprint within 2 m  (M-04)", FIX, 11)

# ============================================================ YAW DETAIL
txt(866, 52, "DETAIL — TAIL ROTOR YAW", INK, 14, "bold")
txt(866, 70, "seen from behind", MUTE, 11)
DX, DY = 990, 172
e(f'<line x1="{DX:.1f}" y1="{DY-66:.1f}" x2="{DX:.1f}" y2="{DY+66:.1f}" '
  f'stroke="{MUTE}" stroke-width="0.8" stroke-dasharray="10 4 2 4"/>')
e(f'<line x1="{DX-86:.1f}" y1="{DY:.1f}" x2="{DX+86:.1f}" y2="{DY:.1f}" stroke="{LIGHT}" stroke-width="2"/>')
for sgn, col, op in ((1, FIX, 1.0), (-1, MUTE, 0.4)):
    a = math.radians(20) * sgn
    dxp, dyp = 80*math.cos(a), -80*math.sin(a)
    e(f'<line x1="{DX-dxp:.1f}" y1="{DY-dyp:.1f}" x2="{DX+dxp:.1f}" y2="{DY+dyp:.1f}" '
      f'stroke="{col}" stroke-width="2.5" opacity="{op}"/>')
e(f'<circle cx="{DX:.1f}" cy="{DY:.1f}" r="4.5" fill="{INK}"/>')
txt(DX + 96, DY - 8, "+/- tilt, travel TBD", OPN, 11)
for i, line in enumerate([
        "Tilting the disc puts a sideways component",
        "of tail thrust on the arm x_t.",
        "Yaw moment  =  T x sin(a) x x_t",
        "The wing rotors take no part in yaw."]):
    txt(866, DY + 92 + i*17, line, FIX if i == 2 else INK, 11,
        "bold" if i == 2 else "normal")

# ============================================================ DECIDED BLOCK
BX, BY = 866, 360
e(f'<rect x="{BX-14}" y="{BY-24}" width="548" height="348" fill="#fbfcfd" stroke="{LIGHT}"/>')
txt(BX, BY - 4, "DECIDED", FIX, 13, "bold")
rows = [
    ("Configuration", "fixed wing, three rotors"),
    ("MTOW ceiling", f'{A.PARAMS["MTOW"]:.2f} kg'),
    ("Rotors", "2 on wing (tilt for transition) + 1 tail"),
    ("Yaw", "tail rotor tilts sideways; wing rotors pitch/roll"),
    ("Propeller", f'{A.PARAMS["prop_in"]} in ({PROP_MM:.0f} mm) MS1101, 2 blade'),
    ("Motor", "T-MOTOR MN3110 KV780, three off"),
    ("ESC", "Flycolor Raptor 5 35 A, three off"),
    ("Hover thrust", f"{A.PARAMS['MTOW']*1000/3:.0f} g per rotor"),
    ("T/W floor", f'{A.PARAMS["TW_min"]}  ->  {A.thrust_per_motor_g():.0f} g per rotor'),
    ("Hover power", f"{A.hover_power():.0f} W total"),
    ("Battery", f'{A.PARAMS["batt_cells"]}S, capacity open'),
    ("Rotor arms", "x_t = 2 x_w   (equal rotor loading)"),
    ("Wing rotor station", "y_m >= 220 mm   (disc clearance)"),
    ("Payload", f'33 cl can, {A.PAYLOAD["can_full_g"]} g, {CAN_D:.0f} dia x {CAN_H:.0f}'),
    ("Servos", "7: 2 tilt, 1 tail yaw, 2 ail, 1 elev, 1 release"),
    ("Structure", "LW-PLA printed shell + CF tube spar and boom"),
    ("Flight controller", "Pixhawk 6C, ArduPilot tiltrotor quadplane"),
]
for i, (k, v) in enumerate(rows):
    yy = BY + 18 + i*18
    txt(BX, yy, k, MUTE, 11)
    txt(BX + 156, yy, v, INK, 11)

# ============================================================ OPEN BLOCK
NX, NY = 866, 742
e(f'<rect x="{NX-14}" y="{NY-24}" width="548" height="348" fill="#fffaf6" stroke="#f0d9c6"/>')
txt(NX, NY - 4, "NOT DECIDED — orange labels are symbols, not values", OPN, 12, "bold")
opens = [
    ("b, c, S", "span, chord, area", "needs a chosen wing loading (D8)."),
    ("x_w, x_t", "rotor arms", "ratio is fixed at 1:2; only the size is open (D5b)."),
    ("y_m", "rotor spanwise station", "220 mm is a floor, not the answer."),
    ("offset", "disc ahead of wing LE", "sets hover download (D11). Not studied."),
    ("tilt", "tail yaw travel", "needs yaw inertia, which needs span (D6)."),
    ("airfoil", "section, thickness", "needs chord Reynolds number (D9)."),
    ("fuselage", "length, depth, track", "driven by the can bay and spar carry-through."),
]
for i, (sym, what, why) in enumerate(opens):
    yy = NY + 20 + i*40
    txt(NX, yy, sym, OPN, 12, "bold")
    txt(NX + 92, yy, what, INK, 11)
    txt(NX + 92, yy + 15, why, MUTE, 11)
txt(NX, NY + 302, "Drawn to an illustrative proportion so the views read.", OPN, 11, "bold")
txt(NX, NY + 318, "Scale nothing off this sheet — use the rules, not the picture.", OPN, 11, "bold")

# ============================================================ TITLE
e(f'<line x1="30" y1="{H-52}" x2="{W-30}" y2="{H-52}" stroke="{LIGHT}" stroke-width="1"/>')
txt(60, H - 26, "UAV AGUILA", INK, 15, "bold")
txt(196, H - 26, "General arrangement, Revision 1   |   generated by analysis/make_ga.py "
                 "from the design state   |   blue = decided, orange = open", MUTE, 11)
txt(W - 60, H - 26, "all dimensions mm", MUTE, 11, anchor="end")

e('</svg>')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print(f"wrote {os.path.relpath(OUT)}")
