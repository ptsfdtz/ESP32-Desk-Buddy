"""KiCad 10. Verify the V3 design and the two Excellon files in its release archive.

Run with KiCad Python after the standard ERC and DRC. The checks cover this
project's chosen fabrication limits. Coupon eligibility is checked by JLC.
"""
from collections import Counter
from itertools import combinations
from math import dist, hypot
from pathlib import Path
import hashlib
import re
import zipfile

import pcbnew as pcb

DIR = Path(__file__).resolve().parents[1]
NAME = "esp32-monitor-v2-free"
BOARD = DIR / (NAME + ".kicad_pcb")
ZIP = DIR / "review" / (NAME + "-gerber.zip")


def mm(point):
    return (point.x / 1e6, point.y / 1e6)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def drills(data):
    """Read metric KiCad decimal Excellon including alternate G85 slots."""
    require("METRIC" in data and data.strip().endswith("M30"), "Drill format")
    tools = {k: float(d) for k, d in re.findall(r"^(T\d+)C([\d.]+)", data, re.M)}
    result = Counter()
    for line in data.splitlines():
        if line in tools:
            diameter = tools[line]
        elif line.startswith("X"):
            pts = [(float(x), -float(y)) for x, y in re.findall(r"X(-?[\d.]+)Y(-?[\d.]+)", line)]
            require(len(pts) == 1 + int("G85" in line), line)
            center = tuple(round((x+y)/2, 5) for x, y in zip(pts[0], pts[-1]))
            result[center, diameter, round(dist(pts[0], pts[-1]), 5)] += 1
    return result


def main():
    board = pcb.LoadBoard(str(BOARD))
    rules = board.GetDesignSettings()
    outline = pcb.SHAPE_POLY_SET()
    require(board.GetBoardPolygonOutlines(outline, False) and outline.OutlineCount() == 1, "Board outline")
    box = outline.BBox()
    area = outline.Area() / 1e12
    require((box.GetWidth(), box.GetHeight()) == (44000000, 45000000), "V3 outline")
    require(board.GetCopperLayerCount() == 4 and rules.GetBoardThickness() == 1600000, "Stackup")
    require(rules.m_MinClearance >= 150000 and rules.m_CopperEdgeClearance >= 300000, "Copper rules")
    require(rules.m_HoleToHoleMin >= 254000, "Hole spacing")
    require(not rules.m_CapVias and not rules.m_FillVias, "Premium via options")
    fps = {f.GetReference(): f for f in board.GetFootprints()}
    require(len(fps) == 90 and {r for r, f in fps.items() if f.IsDNP()} == {"R22"}, "Assembly variant")
    require(fps["J2"].GetLayer() == fps["J5"].GetLayer() == pcb.B_Cu, "USB faces")
    for ref, x, y, angle in (("J2", 140.325, 122.50, -90), ("J5", 122, 141.15, 180)):
        require(mm(fps[ref].GetPosition()) == (x, y), ref + " V2 mounting position")
        require(fps[ref].GetOrientationDegrees() % 360 == angle % 360, ref + " orientation")
    for net, pins in {
        "USB_D+": "U1.14 J2.A6 J2.B6 J5.3 D1.3 D1.4",
        "USB_D-": "U1.13 J2.A7 J2.B7 J5.4 D1.1 D1.6",
        "USB_VBUS": "J2.A4 J2.B4 J2.A9 J2.B9 U13.1 U14.3",
        "POGO_VBUS": "J5.1 U14.1 U13.3",
        "VBUS": "U13.6 U14.6 D1.5 U2.13",
        "SYS_3V3": "U8.8 U11.3 U11.4 U11.5 U1.2",
        "GND": "J5.2 J3.2 J6.2 U8.4 U11.13 U2.5 R22.1",
        "VINA_BYP": "U11.1 C11.1",
        "CE_N": "U2.4 R21.1 R22.2",
        "BAT": "J3.1 U2.2 U2.3",
        "TS": "J6.1 U2.1",
    }.items():
        for key in pins.split():
            ref, number = key.split(".")
            require(fps[ref].FindPadByNumber(number).GetNetname() == "/" + net, key)
    plated, bare = Counter(), Counter()
    lands = []
    for ref, fp in fps.items():
        for pad in fp.Pads():
            size = mm(pad.GetDrillSize())
            if min(size) > 0:
                require(min(size) >= 0.5, ref + " mechanical drill")
                table = bare if pad.GetAttribute() == pcb.PAD_ATTRIB_NPTH else plated
                table[mm(pad.GetPosition()), min(size), round(max(size)-min(size), 5)] += 1
            elif pad.GetNumber():
                rect = pad.GetBoundingBox()
                lands.append((ref, mm(rect.GetOrigin()), mm(rect.GetEnd())))
    vias, widths = [], []
    min_pad_gap = float("inf")
    for track in board.GetTracks():
        if not isinstance(track, pcb.PCB_VIA):
            a, b = track.GetStart(), track.GetEnd()
            dx, dy = abs(a.x - b.x), abs(a.y - b.y)
            require(max(dx, dy) > 0 and (not dx or not dy or dx == dy),
                    f"Non-45-degree or zero-length track on {track.GetNetname()}")
            widths.append(track.GetWidth()/1e6)
            continue
        require(track.GetFrontWidth() == 450000 and track.GetDrillValue() == 300000, "Via geometry")
        require(track.IsTented(pcb.F_Cu) and track.IsTented(pcb.B_Cu), "Exposed via")
        x, y = mm(track.GetPosition())
        vias.append((x, y))
        plated[(x, y), 0.30, 0.0] += 1
        for ref, (a, b), (c, d) in lands:
            distance = hypot(max(a-x, x-c, 0), max(b-y, y-d, 0))
            min_pad_gap = min(min_pad_gap, distance - 0.225)
            require(distance > 0.225, f"Via annulus overlaps SMD land bounds at {ref}")
    print(f"Min via annulus gap to numbered SMD bounding boxes {min_pad_gap:.5f} mm")
    gap = min(dist(a, b) for a, b in combinations(vias, 2)) - 0.30
    require(gap >= 0.254 and min(widths) >= 0.15, "Via gap or trace width")
    count = plated.total() + bare.total()
    density = count * 1e6 / area
    require(density <= 150000, "Drill surcharge threshold")
    with zipfile.ZipFile(ZIP) as z:
        files = z.namelist()
        require(len(files) == 11 and all(Path(f).name == f for f in files) and z.testzip() is None, "ZIP format")
        for ext in (".gtl", ".g1", ".g2", ".gbl", ".gts", ".gbs", ".gto", ".gbo", ".gm1"):
            data = z.read(next(f for f in files if f.endswith(ext)))
            require(b"MOMM" in data and data.strip().endswith(b"M02*"), ext)
        for suffix, target in (("-PTH.drl", plated), ("-NPTH.drl", bare)):
            require(drills(z.read(NAME + suffix).decode()) == target, suffix + " mismatch")
    print(f"Board 44 x 45 mm, 4 layers, FR4 1.6 mm, net area {area:.2f} mm^2")
    print(f"Min trace {min(widths):.3f} mm, min via hole gap {gap:.5f} mm")
    print(f"{len(vias)} tented 0.45/0.30 mm vias, {count} total drill/slot features, {density:.0f}/m^2")
    print("USB, charge, RTC, assembly and 11-file archive checks passed")
    for f in (BOARD, ZIP):
        print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name)


if __name__ == "__main__":
    main()

