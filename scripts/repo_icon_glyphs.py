# =============================================================================
# Electro Hobby 3D - scripts/repo_icon_glyphs.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0 - see LICENSE.md
#
# The data of scripts/repo_icons.py: the colours of each ecosystem, the glyph of
# each role and which role a repository has. Every glyph is drawn around (0,0),
# about 44 x 44, with strokes only; none of them is a third-party logo.
# =============================================================================
"""Colours, glyphs and roles of the repository icons."""

# face (light, dark), side faces (light, dark), rim, ink of the glyph
ECOSYSTEM_COLOURS = {
    "HYDRA-UMC": ("#3FEFFF", "#0077CC", "#00598F", "#003A60", "#BFF8FF", "#FFFFFF"),
    "URTC": ("#FFB84D", "#E06A00", "#A34A00", "#6E3000", "#FFE1B8", "#FFFFFF"),
    "ARMOR": ("#3DFFA5", "#009955", "#00703F", "#004A2A", "#C4FFE2", "#FFFFFF"),
    "EH3D": ("#FFD54F", "#D99000", "#9C6600", "#684300", "#FFEFC0", "#1A1200"),
    "SYNWAVE": ("#FF4D5E", "#8B0000", "#2A2B30", "#0B0B0D", "#D8DDE4", "#FFFFFF"),
    "NEXUSWAVE": ("#FFFFFF", "#7DD3FC", "#0284C7", "#075985", "#E2E8F0", "#0369A1"),
    "TOOLS": ("#B9A7FF", "#5B3FD0", "#3F2A99", "#281A66", "#E5DEFF", "#FFFFFF"),
}

# name prefix -> ecosystem; a repository with none of them belongs to the Tools group
PREFIXES = (
    ("HYDRA-UMC", "HYDRA-UMC"), ("URTC", "URTC"), ("ARMOR", "ARMOR"), ("EH3D", "EH3D"),
    ("SYNWAVE", "SYNWAVE"), ("NEXUSWAVE", "NEXUSWAVE"), ("TOOLS", "TOOLS"), ("ELECTRO-HOBBY-3D", "TOOLS"),
)


def _d(path: str) -> str:
    return f'<path d="{path}"/>'


def _c(x: float, y: float, r: float) -> str:
    return f'<circle cx="{x}" cy="{y}" r="{r}"/>'


def _r(x: float, y: float, w: float, h: float, rx: float = 3) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'


GLYPHS = {
    # platform
    "motion": _d("M-20 19V-20M-20 19H20M-15 14C-3 14-7-14 5-14H18"),
    "os": _d("M0-21 21-11 0-1-21-11ZM-21 0 0 10 21 0M-21 11 0 21 21 11"),
    "sdk": _r(-20, -2, 19, 19, 2) + _r(1, -2, 19, 19, 2) + _r(-9.5, -21, 19, 19, 2),
    "hub": _c(0, 0, 7) + _d("M0-7V-15M0 7V15M-7 0H-15M7 0H15") + _c(0, -18, 3) + _c(0, 18, 3) + _c(-18, 0, 3) + _c(18, 0, 3),
    "core": _d("M0-21 18-10.5V10.5L0 21-18 10.5V-10.5ZM-18-10.5 0 0 18-10.5M0 0V21"),
    "server": _r(-18, -20, 36, 11) + _r(-18, -5.5, 36, 11) + _r(-18, 9, 36, 11) + _d("M-11-14.5h1M-11 0h1M-11 14.5h1M2-14.5h10M2 0h10M2 14.5h10"),
    "studio": _r(-21, -19, 42, 29) + _d("M-9 20H9M0 10V20M-12-12V3M0-12V3M12-12V3") + '<path d="M-16-6h8M-4 0h8M8-9h8" stroke-width="5"/>',
    "kit": _d("M-20-6H20V18H-20ZM-8-6V-15H8V-6M-20 5H20M0 1V9"),
    "suite": _r(-21, -18, 42, 36) + _d("M-21-8H21M-7-8V18M-14-13h.1M-7-13h.1M1 1H13M1 10H13"),
    "touch": _d("M-6 8V-12a4 4 0 0 1 8 0V1l12 3q4 1 3 6l-3 11H-1L-14 7q2-5 8 1") + _d("M-13-10a13 13 0 0 1 4-9M9-19a13 13 0 0 1 4 9"),
    "android": _r(-13, -22, 26, 44, 5) + _d("M-4-16h8M-9 13 -5 9V17ZM0 13h.1M6 10h3v6h-3z"),
    "ios": _r(-14, -22, 28, 44, 7) + _d("M-4-16h8M-6-7h3v3h-3zM3-7h3v3H3zM-6 2h3v3h-3zM3 2h3v3H3zM-5 16H5"),
    "watch": _r(-13, -13, 26, 26, 7) + _d("M-8-13 -6-22H6L8-13M-8 13 -6 22H6L8 13M0-6V1L5 3M13-4h3"),
    "updater": _d("M-17-4a18 18 0 0 1 31-9M17 4a18 18 0 0 1-31 9M15-22v10H5M-15 22V12H-5"),
    "docs": _d("M0-14C-6-19-14-19-21-16V16C-14 13-6 13 0 18 6 13 14 13 21 16V-16C14-19 6-19 0-14ZM0-14V18"),
    # robots and models
    "arm": _d("M-18 20H2M-8 20V9L-12-6 4-16 13-8") + _c(-12, -8, 4) + _c(4, -17, 4) + _d("M10-9 9 0M16-7 20 1"),
    "meshedit": _d("M-20 16-8-14 4 16ZM-8-14 4-8 4 16M8 8 17-19l5 2L13 10l-6 5z"),
    "mesh": _d("M0-21 20-7 12 17H-12L-20-7ZM0-21-12 17M0-21 12 17M-20-7H20M-20-7 12 17M20-7-12 17"),
    "twin": _r(-20, -20, 27, 27) + _r(-7, -7, 27, 27),
    "atom": '<ellipse rx="21" ry="8"/><ellipse rx="21" ry="8" transform="rotate(60)"/><ellipse rx="21" ry="8" transform="rotate(120)"/>' + _d("M0 0h.1"),
    "loop": _r(-20, -10, 15, 20) + '<rect x="5" y="-10" width="15" height="20" rx="3" stroke-dasharray="4 5"/>' + _d("M-12-15Q0-26 12-15M12-15 11-21M12-15 6-14M12 15Q0 26-12 15M-12 15-11 21M-12 15-6 14"),
    "droid": _r(-10, -21, 20, 14, 5) + _d("M-4-14h.1M4-14h.1M-12-1H12V10H-12ZM-12 1-20 10M12 1 20 10M-6 10V21H-11M6 10V21H11"),
    "cart": _d("M-20 8V-4H20V8ZM-13-4V-18H9V-4M14-4V-11") + _c(-11, 15, 5) + _c(11, 15, 5),
    "drone": _r(-7, -7, 14, 14, 4) + _d("M-7-7-13-13M7-7 13-13M-7 7-13 13M7 7 13 13") + _c(-15, -15, 6) + _c(15, -15, 6) + _c(-15, 15, 6) + _c(15, 15, 6),
    # vision, voice, intelligence
    "camera": _r(-21, -11, 42, 30, 5) + _d("M-10-11-6-18H6L10-11M13-4h.1") + _c(0, 4, 8),
    "stream": _r(-20, -16, 27, 32, 4) + _d("M-11-7 0 0-11 7ZM12-9q6 9 0 18M17-15q11 15 0 30"),
    "detect": _d("M-21-12V-21H-12M12-21H21V-12M21 12V21H12M-12 21H-21V12") + _r(-8, -8, 16, 16, 2),
    "shield": _d("M0-21 18-14V0Q17 14 0 22-17 14-18 0V-14ZM0-10V4M0 12h.1"),
    "target": _c(0, 0, 14) + _c(0, 0, 3) + _d("M0-22V-10M0 10V22M-22 0H-10M10 0H22"),
    "brain": _d("M0-17C-7-24-18-18-15-10-23-7-22 6-15 8-17 17-7 23 0 17 7 23 17 17 15 8 22 6 23-7 15-10 18-18 7-24 0-17ZM0-17V17M-15-10q7 0 8 7M15 8q-7-1-8-8"),
    "eyeact": _d("M-21-6Q0-26 21-6 0 14-21-6ZM0 12V22M-7 16 0 22 7 16") + _c(0, -6, 5),
    "mic": _r(-8, -22, 16, 27, 8) + _d("M-15-4a15 15 0 0 0 30 0M0 11V20M-9 20H9"),
    "flow": _r(-9, -21, 18, 11, 2) + _r(-21, 9, 16, 12, 2) + _r(5, 9, 16, 12, 2) + _d("M0-10V0M-13 9V0H13V9"),
    "question": _d("M-20-18H20V11H1L-10 21V11H-20ZM-6-9q0-6 6-6t6 6q0 4-6 6v2M0 5h.1"),
    "serverai": _r(-20, 1, 40, 9) + _r(-20, 13, 40, 9) + _d("M-12 5.5h.1M-12 17.5h.1M-5-22Q-3-13 6-11-3-9-5 0-7-9-16-11-7-13-5-22ZM12-14V-5M7-9.5H17"),
    "gaugeai": _d("M-19 12A20 20 0 1 1 11 15M-1 0 8-9M-17 19H3M14 9q1 5 7 6-6 1-7 7-1-6-7-7 6-1 7-6Z"),
    "sparkle": _d("M-7-20Q-5-5 8-3-5-1-7 14-9-1-22-3-9-5-7-20ZM12 2q1 8 9 9-8 1-9 9-1-8-9-9 8-1 9-9ZM14-20v10M9-15h10"),
    "maskzone": _d("M-21-12 4-21 21-4 12 20-17 14Z") + '<circle cx="0" cy="0" r="8" stroke-dasharray="5 4"/>' + _d("M0 0h.1"),
    "fiducial": _c(0, 0, 9) + _d("M0 0h.1M-21-13V-21H-13M13-21H21V-13M21 13V21H13M-13 21H-21V13M0-17V-13M0 13V17M-17 0H-13M13 0H17"),
    # fleet and data
    "fleet": _c(0, -13, 8) + _c(-13, 11, 8) + _c(13, 11, 8) + _d("M-4-6-9 4M4-6 9 4M-5 11H5"),
    "clocksync": _c(0, 0, 10) + _d("M0-6V0H5M-20-6A21 21 0 0 1 14-16M14-16 6-17M14-16 15-8M20 6A21 21 0 0 1-14 16M-14 16-6 17M-14 16-15 8"),
    "path": _c(-14, 15, 5) + _c(14, -15, 5) + _d("M-9 15H6a8 8 0 0 0 0-16H-6a7 7 0 0 1 0-14H9"),
    "queue": _d("M-20-15H4M-20 0H4M-20 15H4M15 18V-17M9-10 15-18 21-10"),
    "heal": _d("M0 20C-28 2-22-20-9-18-4-17-1-14 0-10 1-14 4-17 9-18 22-20 28 2 0 20ZM0-6V8M-7 1H7"),
    "database": '<ellipse cx="0" cy="-14" rx="18" ry="7"/>' + _d("M-18-14V14C-18 23 18 23 18 14V-14M-18 0C-18 9 18 9 18 0"),
    "funnel": _d("M-20-17H20L6 1V19L-6 14V1ZM-10-23h.1M2-23h.1M12-23h.1"),
    "pulse": _d("M-22 2H-12L-6-17 3 18 9-6 13 2H22"),
    "chart": _d("M-20-20V19H20M-10 19V5M1 19V-6M12 19V-17"),
    "factory": _d("M-21 20V-16H-12V-2L1-10V-2L14-10V-2L21-6V20ZM-11 10h.1M1 10h.1M12 10h.1"),
    "tree": _c(-13, -15, 5) + _r(6, -6, 13, 12, 2) + _r(6, 11, 13, 11, 2) + _d("M-13-10V17H6M-13 0H6"),
    "broker": _c(0, 0, 5) + _d("M-9-9q-7 9 0 18M9-9q7 9 0 18M-16-16q-11 16 0 32M16-16q11 16 0 32"),
    "plug": _d("M-9-22V-10M9-22V-10M-15-10H15V0a15 12 0 0 1-30 0ZM0 12V22"),
    "topics": _c(-15, -13, 6) + _c(15, 13, 6) + _d("M-7-13H16M10-19 16-13 10-7M7 13H-16M-10 7-16 13-10 19"),
    "bridge": _d("M-22 10H22M-16 18V-8M16 18V-8M-22 6Q-18-8-16-8 0 16 16-8 18-8 22 6M-8 3v7M0 5v5M8 3v7"),
    "correlate": _d("M-20-20V20H20M-12 12 16-15M-9 3h.1M-2 7h.1M2-7h.1M11-3h.1M13-16h.1"),
    # machines
    "endmill": _d("M-9-22H9V-6H-9ZM-7-6V15L0 21 7 15V-6M-7 9 7 0M-7-1 7-10M-18 21h.1M18 21h.1"),
    "drill": _d("M-10-22H10V-12H-10ZM-6-12V10L0 22 6 10V-12M-6 2 6-6M-6 12 6 4"),
    "routepath": _d("M-20 19V-19H0V2H18V19M12 13 18 19 24 13") + _c(-20, 19, 3),
    "gantry": _d("M-20 21V-19H20V21M-20-9H20M-8-9V1H8V-9M0 1V9M-12 16H12M-22 21H22"),
    "laser": _d("M-9-22H9V-10L4-5H-4L-9-10ZM0-5V10M-9 9-14 6M9 9 14 6M-6 15-10 20M6 15 10 20M0 16V22M-20 14H-15M15 14H20"),
    "printer": _d("M-18 21V-21H18V21M-22 21H22M-18-11H18M-6-11V-4L0 2 6-4V-11M-9 14H9M-6 8H6"),
    "pickplace": _d("M-5-22V-8H5V-22M0-8V0M-6 0H6M-12 8H12V18H-12ZM-12 13h-6M12 13h6"),
    "nozzle": _d("M-7-22H7V-8H-7ZM-4-8-2 8H2L4-8M-14 2Q-18 9-14 12M14 2Q18 9 14 12M-10 20H10"),
    "reel": _c(-5, -5, 16) + _c(-5, -5, 4) + _d("M-5 11H22V21H-5M3 16h.1M11 16h.1M19 16h.1"),
    "isolation": _r(-8, -8, 16, 16, 4) + _r(-15, -15, 30, 30, 8) + '<rect x="-22" y="-22" width="44" height="44" rx="12" stroke-dasharray="6 5"/>',
    "stencil": _r(-21, -18, 42, 36) + _d("M-13-8h6M-3-8h6M7-8h6M-13 0h6M7 0h6M-13 8h6M-3 8h6M7 8h6"),
    "layers": _d("M-20-5 0-15 20-5 0 5ZM-20 5 0 15 20 5M-20-15 0-23 20-15"),
    "toolrack": _d("M-21 8H21V18H-21ZM-13 8V-14L-10-21-7-14V8M3 8V-12H-1L3-19 7-12H3M14 8V-18"),
    "jog": _c(0, 0, 8) + _d("M-6-15 0-21 6-15M-6 15 0 21 6 15M-15-6-21 0-15 6M15-6 21 0 15 6"),
    "headcam": _c(-6, -6, 11) + _c(-6, -6, 3) + _d("M10 1V14M6 14H14M10 19v3M-19 16H1M-6 5V16"),
    "level": _d("M-22 14Q-11 2 0 12T22 8M-14-18V-2M0-18V2M14-18V-6M-17-7-14-2-11-7M-3-3 0 2 3-3M11-11 14-6 17-11"),
    # electronics and radio
    "node": _r(-12, -4, 24, 24) + _d("M-12 3h-7M-12 13h-7M12 3h7M12 13h7M0-4v-6M-9-13a12 12 0 0 1 18 0M-15-18a20 20 0 0 1 30 0"),
    "chip": _r(-13, -13, 26, 26) + _r(-5, -5, 10, 10, 1) + _d("M-7-13V-21M7-13V-21M-7 13V21M7 13V21M-13-7H-21M-13 7H-21M13-7H21M13 7H21"),
    "fpga": _r(-17, -17, 34, 34) + _d("M-7-17V17M5-17V17M-17-7H17M-17 5H17M-11-22v5M1-22v5M12-22v5M-11 22v-5M1 22v-5M12 22v-5"),
    "chiplens": _r(-20, -20, 24, 24) + _d("M-14-20v-3M-2-20v-3M-20-14h-3M-20-2h-3M13 13 21 21") + _c(7, 7, 9),
    "board": _r(-21, -16, 42, 32) + _r(-12, -7, 12, 14, 1) + _d("M7-8h.1M13-8h.1M7 0H14M7 8H14M-21-22V-16M-12 16V22M12 16V22"),
    "enclosure": _d("M-21-8H11V19H-21ZM-21-8-11-19H21L11-8M21-19V8L11 19M-13 5h.1M3 5h.1"),
    "pcb": _r(-21, -21, 42, 42, 4) + _d("M-21-8H-8L4 4H12M-21 8H-10L0 18V21M4-21V-10L12-10M14 4h.1M15-10h.1"),
    "io": _r(-9, -19, 18, 38) + _d("M-22-10H-9M-22 0H-9M-22 10H-9M9-10H22M9 0H22M9 10H22"),
    "radar": _c(0, 0, 20) + _d("M0 0 14-14M-10 0a10 10 0 0 1 10-10M7 8h.1M-9 9h.1") + _c(0, 0, 2),
    "solar": _d("M-19 20-11-2H19L11 20ZM-15 9H15M-1-2-9 20M9-2 1 20") + _c(-9, -15, 5) + _d("M-9-24v-.1M-19-15h.1M1-15h.1M-16-22h.1M-2-22h.1"),
    "solarscreen": _r(-21, -19, 42, 31) + _d("M-7 20H7M0 12V20M0-15v.1M0 7v.1M-11-4h.1M11-4h.1M-8-12h.1M8-12h.1M-8 4h.1M8 4h.1") + _c(0, -4, 5),
    "meter": _d("M-20 14A20 20 0 1 1 20 14ZM4-13-6 2H1L-4 12 8-3H1Z"),
    "battery": _r(-20, -12, 36, 26) + _d("M20-4V6M-12-4V6M-3-4V6"),
    "siren": _d("M-13 12V-2a13 13 0 0 1 26 0V12M-18 12H18V20H-18ZM0-21V-23M-18-13-21-15M18-13 21-15M-4 0q0-5 5-5"),
    "power": _c(0, 0, 21) + _d("M4-14-8 3H1L-4 15 9-3H1Z"),
    "amplifier": _d("M-12-18 14 0-12 18ZM-22 0H-12M14 0H22M5-19v8M1-15h8"),
    "rfwave": _d("M-22 0C-18-20-14-20-11 0S-4 20 0 0 7-20 11 0 18 20 22 0"),
    "spectrum": _d("M-21 19H21M-21 19V-20M-15 19 -11 8-8 19M-5 19 0-17 5 19M9 19 13 3 17 19"),
    "tower": _d("M-11 21 0-7 11 21M-6 9H6M-7-9a9 9 0 0 1 0-12M7-9a9 9 0 0 0 0-12M-14-4a18 18 0 0 1 0-20M14-4a18 18 0 0 0 0-20") + _c(0, -13, 3),
    "towerctl": _d("M-20 21-12-4-4 21M-16 10H-8M-12-10a5 5 0 0 1 0-10M4-8H22M4 6H22") + _c(10, -8, 4) + _c(16, 6, 4) + _d("M-12-4v-1"),
    "knob": _c(0, 3, 14) + _d("M0 3 7-7M-20-7h.1M-11-19h.1M11-19h.1M20-7h.1M0-22h.1"),
    "sliders": _d("M-14-20V20M0-20V20M14-20V20") + '<path d="M-19-8h10M-5 9h10M9-4h10" stroke-width="7"/>',
    "waveform": _d("M-21-3V3M-14-11V11M-7-20V20M0-9V9M7-16V16M14-6V6M21-2V2"),
    "equalizer": _r(-21, -18, 42, 36, 5) + _c(-9, -4, 6) + _c(10, -4, 6) + _d("M-9-4v-4M10-4 13-7M-13 10H-5M5 10H15"),
    "scope": _r(-21, -18, 42, 36, 4) + _d("M-14 0Q-9-16-4 0T6 0Q9-9 14-5M-13 11h.1M-4 11h.1"),
    "ipaudio": _d("M-20-6H-12L-2-16V16L-12 6H-20ZM6-7q5 7 0 14M12-13q10 13 0 26M19-19q14 19 0 38"),
    "rds": _r(-21, -2, 42, 23) + _d("M-13 7H5M-13 13H13M-8-10a11 11 0 0 1 16 0M-14-16a19 19 0 0 1 28 0"),
    "media": _d("M-7 13V-17L17-22V8M-7-7 17-12") + _c(-13, 14, 6) + _c(11, 9, 6),
    "encoder": _d("M-22-14-13 0-22 14M22-14 13 0 22 14M-5-15V-3M5-15a4 6 0 1 0 .1 0M-5 3a4 6 0 1 0 .1 0M5 3V15"),
    "mux": _d("M-9-19 9-11V11L-9 19ZM-22-12H-9M-22 0H-9M-22 12H-9M9 0H22"),
    "network": _r(-8, -21, 16, 12) + _r(-22, 9, 15, 12) + _r(7, 9, 15, 12) + _d("M0-9V0M-14 9V0H14V9"),
    "bell": _d("M-17 12C-10 6-14-16 0-16S10 6 17 12ZM-5 18q5 6 10 0M0-16v-6"),
    "braces": _d("M-7-21q-9 0-7 10t-7 11q9 1 7 11t7 10M7-21q9 0 7 10t7 11q-9 1-7 11t-7 10M-4 0h.1M4 0h.1"),
    "palette": _d("M0-21C-30-18-24 26 2 21 11 19-2 9 8 6 17 3 22 8 22-2 21-14 11-22 0-21ZM-12-5h.1M-4-12h.1M7-11h.1M-10 7h.1"),
    # tools and support
    "terminal": _r(-21, -18, 42, 36, 4) + _d("M-13-8-4 0-13 8M2 9H12"),
    "code": _d("M-10-13-22 0-10 13M10-13 22 0 10 13M5-19-5 19"),
    "sandbox": '<rect x="-21" y="-21" width="42" height="42" rx="6" stroke-dasharray="7 6"/>' + _d("M-6-10 11 0-6 10Z"),
    "containers": _r(-21, 4, 19, 15, 2) + _r(2, 4, 19, 15, 2) + _r(-9.5, -13, 19, 15, 2) + _d("M-21 22H21M-15 9v5M8 9v5M-3-8v5"),
    "playloop": _d("M-5-9 10 0-5 9ZM16-12A20 20 0 1 0 20 2M16-12 8-12M16-12 17-20"),
    "stethoscope": _d("M-16-21V-7a11 11 0 0 0 22 0V-21M-5 4v6a10 10 0 0 0 20 0V6") + _c(15, 0, 6),
    "sdcard": _d("M-15-21H7L17-11V21H-15ZM-8-13V-6M-1-13V-6M6-9V-6M1 0V13M-5 8 1 14 7 8"),
    "wrench": _d("M5-20a12 12 0 0 0-8 17L-19 13q-4 4 1 8t8 0L6 5A12 12 0 0 0 21-9L14-2 5-4 3-13Z"),
    "tools": _d("M-18-18-10-20 18 14 13 19ZM-18-18-20-10M18-20 8-10 10-5 15-3 21-13M9-6-19 18"),
    "flask": _d("M-6-21H6M-4-21V-6L-18 16q-2 5 4 5H14q6 0 4-5L4-6V-21M-11 6H11"),
    "package": _d("M-20-10 0-20 20-10V12L0 22-20 12ZM-20-10 0 0 20-10M0 0V22M-10-15 10-5V3"),
    "bolt": _d("M5-22-15 4H-1L-6 22 15-5H1Z"),
    "probe": _r(-18, -21, 24, 42, 4) + _d("M-12-15H0V-5H-12ZM-6 6h.1M6 10Q14 10 14 0V-8M14-8V-20"),
    "browser": _r(-21, -19, 42, 38, 4) + _d("M-21-9H21M-15-14h.1M-8-14h.1") + _c(0, 5, 9) + _d("M-9 5H9M0-4q-8 9 0 18 8-9 0-18"),
    "rack": _d("M-20-22V22M20-22V22M-20-2H20M-20 18H20M-11-2V-14H-5V-2M5-2V-18H11V-2M-11 18V8H-5V18M5 18V6H11V18"),
    "thermocam": _r(-21, -14, 26, 28, 5) + _c(-8, 0, 7) + _d("M11 6V-16a4 4 0 0 1 8 0V6M15 0V9") + _c(15, 13, 7),
    "common": _c(-8, 0, 13) + _c(8, 0, 13),
    "firewall": _d("M-21-16H21V16H-21ZM-21-5H21M-21 6H21M-7-16V-5M9-16V-5M0-5V6M-7 6V16M9 6V16"),
    "toolhead": _d("M-15-21H15V-8H-15ZM-9-8V2H9V-8M-6 2-12 12V21M6 2 12 12V21M0 2V14"),
    "rocket": _d("M0-22C11-13 11-1 8 9H-8C-11-1-11-13 0-22ZM-8 2-17 12V18L-8 13M8 2 17 12V18L8 13M0 15V22M0-7h.1") + _c(0, -7, 4),
    "books": _d("M-20-19H-10V20H-20ZM-10-14H1V20H-10M5-15 14-18 23 17 14 20ZM-20-9H-10M-10 10H1"),
    "bug": _d("M-10-6a10 9 0 0 1 20 0V8a10 12 0 0 1-20 0ZM-10-3H10M0-3V19M-10 3-21 0M10 3 21 0M-10 11-19 19M10 11 19 19M-6-14-12-21M6-14 12-21"),
    "compass": _c(0, -16, 4) + _d("M-2-12-14 20M2-12 14 20M-11 6Q0 15 11 6"),
    "verify": _c(-4, -4, 16) + _d("M8 8 21 21M-11-4-6 2 4-10"),
    "history": _d("M-17-9A19 19 0 1 1-19 2M-17-9-21-18M-17-9-8-11M0-11V1L9 6"),
    "passport": _r(-15, -22, 30, 44, 4) + _c(0, -6, 8) + _d("M-8-6H8M0-14q-7 8 0 16 7-8 0-16M-7 12H7"),
    "thermometer": _d("M-6 6V-16a6 6 0 0 1 12 0V6M0-6V10M13-13h6M13-4h6") + _c(0, 13, 9),
    "branches": _d("M0 21V5C0-6-14-4-14-16M0 5C0-6 14-4 14-16") + _c(-14, -17, 4) + _c(14, -17, 4) + _c(0, 19, 3),
    "pulsescreen": _r(-21, -19, 42, 31) + _d("M-8 21H8M0 12V21M-15-3H-8L-4-12 3 5 7-3H15"),
    "repo": _d("M-16-21H16V21H-10a6 6 0 0 1 0-12H16M-16 15V-15a6 6 0 0 1 6-6M-7-12H7"),
}

# The role of a repository by the part of its name after the ecosystem prefix. A new repository called like one of
# these gets the same glyph on its own.
ROLE_BY_SUFFIX = {
    "OS": "os", "SDK": "sdk", "CONNECTOR-HUB": "hub", "CORE": "core", "CORE-LIBS": "books", "SERVER": "server", "STUDIO": "studio",
    "STUDIO-KIT": "kit", "SUITE": "suite", "SUITE-LAUNCHER": "rocket", "DSI": "touch", "HMI": "touch", "HMI-LOCAL": "touch",
    "ANDROID-CONTROL": "android", "ANDROID": "android", "IOS-CONTROL": "ios", "IOS": "ios", "WATCH": "watch", "WATCH-ANDROID": "watch",
    "EDITOR-URDF": "arm", "EDITOR-STL": "meshedit", "MESHES": "mesh", "VISION-NODE": "camera", "VISION-STREAMER": "stream",
    "DETECTION-HEF": "detect", "SAFETY-ZONES": "shield", "VISUAL-SERVOING-API": "target", "COGNITIVE-NODE": "brain",
    "VLA-ENGINE": "eyeact", "VOICE-UI": "mic", "VOICE-AI": "mic", "SEMANTIC-PLANNER": "flow", "DOCS-QA": "question",
    "LOCAL-TECHNICIAN": "wrench", "ORCHESTRATOR": "fleet", "SWARM-SYNC": "clocksync", "PATH-PLANNER-3D": "path",
    "JOB-DISPATCHER": "queue", "NODE-HEALING": "heal", "TWIN": "twin", "PHYSICS-REPLICA": "atom", "HIL-BRIDGE": "loop",
    "SYNTHETIC-DATA-GEN": "sparkle", "DATALAKE": "database", "TELEMETRY-COLLECTOR": "funnel", "ANOMALY-DETECTOR": "pulse",
    "PRODUCTION-REPORTS": "chart", "GATEWAY-INDUSTRIAL": "factory", "OPCUA-SERVER": "tree", "MQTT-BROKER": "broker",
    "MTCONNECT-ADAPTER": "plug", "BRIDGE-ROS2": "topics", "BRIDGE-OPENPNP": "pickplace", "BRIDGE-PRINTER3D": "printer",
    "BRIDGE-CNC": "endmill", "BRIDGE-LASER": "laser", "BRIDGE-DROIDS": "droid", "BRIDGE-AMR": "cart", "BRIDGE-UAV": "drone",
    "TOOL-CLI": "terminal", "DASHBOARD-AI": "gaugeai", "UPDATER": "updater", "OS-REBUILDER": "sdcard", "OPS-AGENT": "stethoscope",
    "DEVELOPER-NODE": "code", "DEV-SERVER": "sandbox", "DOCS": "docs", "SPEC": "tree",
    "FLASHER": "bolt", "TESTER": "probe", "WEB-STUDIO": "browser", "SMART-RACK": "rack", "VISION-TOOL": "thermocam",
    "COMMON": "common", "GATEWAY": "firewall", "DEVTOOLS": "tools",
    "DEVOPS": "containers", "SIMULATOR": "playloop", "NODE-RADAR": "radar", "NODE-SOLAR": "solar", "NODE-ELECTRICAL": "meter",
    "NODE-ALARM": "siren", "NODE-HMI": "touch", "NODE-SOLAR-HMI": "solarscreen", "HARDWARE": "board", "SERVER-AI": "serverai",
    "VISION": "maskzone", "NETWORK": "network",
    "HYDRA-BRIDGE": "bridge", "DRILLPRO": "drill", "ROUTEPRO": "routepath", "BUNGARD-GUI": "gantry", "PHOENIX-CNC": "endmill",
    "TOOL-MANAGER": "toolrack", "PHOENIX-LASER": "laser", "ISOCAM": "isolation", "CAM-DEBUGGER": "bug", "GERBERVIEWER": "layers",
    "STENCILCAM": "stencil", "PHOENIX-PNP": "pickplace", "NODE-BUNGARD": "node", "NODE-BUNGARD-HMI": "touch",
    "NODE-BUNGARD-AUX": "headcam", "NODE-HMI-GUI": "jog", "NODE-PNP-FEEDER": "reel", "NODE-PNP-HEAD": "nozzle",
    "PHOENIX-PCB": "pcb", "PHOENIX-CAD": "compass", "PHOENIX-3DP": "printer", "DESIGN-VERIFIER": "verify",
    "VALIDATION-LAB": "flask", "DESIGN-HISTORY": "history", "PROJECT-PASSPORT": "passport", "COMPONENT-INTELLIGENCE": "chiplens",
    "MANUFACTURING-PROFILE": "sliders", "THERMAL-LAB": "thermometer", "LAB-BRIDGE": "correlate", "DESIGN-EXPLORER": "branches",
    "VISION-STUDIO": "fiducial", "AUTOLEVEL": "level",
    "MEDIA": "media", "ENCODER": "encoder", "MUX": "mux", "BROADCAST": "tower", "CONTROL": "knob", "FPGA": "fpga", "RF": "rfwave",
    "RF-ANALYZER": "spectrum", "PA": "amplifier", "POWER": "power", "FIRMWARE": "chip", "INFRA": "package", "TOOLS": "tools",
    "TEST": "flask",
    "API": "braces", "AUDIO-DSP": "waveform", "NODE-IP-MPX": "ipaudio", "NODE-RDS": "rds", "NODE-AUDIO-PROCESSOR": "equalizer",
    "NODE-MONITOR": "scope", "NODE-TRANSMITTER-CONTROL": "towerctl", "MONITORING": "bell", "UI": "palette",
    "GITHUB-ACTIONS-MONITOR": "pulsescreen", "GITHUB-ACTIONS-MONITOR-ANDROID": "android", "GITHUB-ACTIONS-MONITOR-WATCH": "watch",
}

# the few names whose suffix means something else in their own ecosystem
ROLE_BY_NAME = {
    "HYDRA-UMC": "motion",
    "URTC": "toolhead",
    "ARMOR-HARDWARE": "enclosure",
}

# For a new repository whose suffix is not above: the first word of this list that its name contains decides.
ROLE_BY_WORD = (
    ("UPDATER", "updater"), ("DOCS", "docs"), ("SDK", "sdk"), ("BRIDGE", "bridge"), ("WATCH", "watch"), ("IOS", "ios"),
    ("ANDROID", "android"), ("HMI", "touch"), ("RADAR", "radar"), ("SOLAR", "solar"), ("BATTERY", "battery"), ("BMS", "battery"),
    ("ALARM", "siren"), ("CAMERA", "camera"), ("VISION", "camera"), ("AUDIO", "waveform"), ("VOICE", "mic"), ("RDS", "rds"),
    ("RF", "rfwave"), ("LASER", "laser"), ("CNC", "endmill"), ("PCB", "pcb"), ("PRINTER", "printer"), ("3DP", "printer"),
    ("PNP", "pickplace"), ("FIRMWARE", "chip"), ("HARDWARE", "board"), ("NODE", "node"), ("WEB", "browser"), ("STUDIO", "studio"),
    ("SERVER", "server"), ("GATEWAY", "firewall"), ("TEST", "flask"), ("SIMULATOR", "playloop"), ("CLI", "terminal"),
    ("TOOL", "tools"), ("TOOLS", "tools"), ("MONITOR", "pulsescreen"), ("CORE", "core"),
)
