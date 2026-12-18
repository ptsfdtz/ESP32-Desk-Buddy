"""KiCad 10. Measure V3 copper lengths and check the refilled high-speed references."""
from collections import Counter, defaultdict
from heapq import heappop, heappush
from math import ceil, dist
from pathlib import Path
import argparse
import pcbnew as pcb

LCD = ("LCD_SCK", "LCD_D0", "LCD_D1", "LCD_D2", "LCD_D3")
USB = ("USB_D+", "USB_D-")


def xy(point):
    return point.x / 1e6, point.y / 1e6


def check(condition, message):
    if not condition:
        raise ValueError(message)


def walk(net, traces, source, start_layer):
    # Only used for the two USB trees. Branches meet at segment endpoints.
    graph = defaultdict(list)
    for a, b, layer in traces[net]:
        u, v = (a, layer), (b, layer)
        graph[u].append((v, dist(a, b)))
        graph[v].append((u, dist(a, b)))
    best = {}
    queue = [(0, (source, start_layer))]
    while queue:
        length, point = heappop(queue)
        if point not in best:
            best[point] = length
            for dest, delta in graph[point]:
                heappush(queue, (length + delta, dest))
    return best


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / ("esp32-monitor-v2-free.kicad_pcb"))
    parser.add_argument("--measure", action="store_true", help="Print metrics without V3 routing targets")
    args = parser.parse_args()
    board = pcb.LoadBoard(str(args.file.resolve()))
    pcb.ZONE_FILLER(board).Fill(board.Zones())
    def pad(ref, number):
        return xy(board.FindFootprintByReference(ref).FindPadByNumber(number).GetPosition())
    traces, via = defaultdict(list), defaultdict(list)
    lengths, layers = Counter(), Counter()
    for track in board.GetTracks():
        net = track.GetNetname().lstrip("/")
        a, b = xy(track.GetStart()), xy(track.GetEnd())
        if isinstance(track, pcb.PCB_VIA):
            via[net].append(a)
        else:
            check(track.GetClass() == "PCB_TRACK", "Only straight tracks are supported")
            traces[net].append((a, b, track.GetLayer()))
            lengths[net] += dist(a, b)
            layers[track.GetLayer()] += dist(a, b)
    print("Board", args.file.name, " | trace lengths in mm, excluding barrel thickness")
    print("Total %.3f, In2 %.3f, vias %d" % (lengths.total(), layers[pcb.In2_Cu], sum(map(len, via.values()))))
    check(layers[pcb.In1_Cu] == 0, "Signals in GND plane")
    for name in LCD + ("LCD_CS", "LCD_RST", "LCD_TE", "I2C_SDA", "I2C_SCL", "MIC_SCK",
                       "MIC_SD", "MIC_WS", "SPK_BCLK", "SPK_DIN", "SPK_SD", "RGB_GPIO42",
                       "TOF_XSHUT", "ILIM", "ISET", "BAT", "VBUS"):
        print("%-12s %7.3f mm %2d vias" % (name, lengths[name], len(via[name])))
    print("QSPI clock and data %.3f mm, %d vias" %
          (sum(lengths[n] for n in LCD), sum(len(via[n]) for n in LCD)))
    for r, a, t, b in [("U1","2","C2","1"), ("U1","2","C1","1"), ("J1","10","C23","1")]:
        print("%s.%s to %s.%s pad centres %.3f mm" % (r, a, t, b, dist(pad(r,a), pad(t,b))))
    grounds = {}
    for zone in board.Zones():
        l = zone.GetLayer()
        if l not in (pcb.In1_Cu, pcb.In2_Cu) or not zone.GetNetname():
            continue
        polys = zone.GetFilledPolysList(l)
        print(board.GetLayerName(l), zone.GetNetname(), "polygons", polys.OutlineCount())
        if zone.GetNetname() == "/GND":
            grounds[l] = polys
        if not args.measure and l == pcb.In2_Cu:
            check(polys.OutlineCount() == 1, "Split " + zone.GetNetname())
    print("Reference check, centre line samples over GND / all samples outside local antipads")
    for net in LCD + USB:
        count = Counter()
        holes = [(pos, .46) for pos in via[net]]
        if net in USB:
            holes.append((pad("J5", "3" if net == USB[0] else "4"), .88))
        if not args.measure:
            check(len(via[net]) == 1, net + " via count")
        for a, b, layer in traces[net]:
            if layer not in (pcb.F_Cu, pcb.B_Cu):
                check(args.measure, net + " inner routing")
                continue
            ref = pcb.In1_Cu if layer == pcb.F_Cu else pcb.In2_Cu
            steps = ceil(dist(a,b) / .02)
            for i in range(steps):
                q = tuple(x+(y-x)*(i+.5)/steps for x,y in zip(a,b))
                if any(dist(q, h) < radius for h,radius in holes):
                    continue
                count["all"] += 1
                if grounds[ref].Contains(pcb.VECTOR2I_MM(*q)):
                    count["covered"] += 1
        print(net, count["covered"], "/", count["all"])
        if not args.measure:
            check(count["all"] == count["covered"] > 0, "Reference gap " + net)
    paths = []
    for n, num in zip(USB, ("14", "13")):
        graph = walk(n, traces, pad("U1", num), pcb.B_Cu)
        # The sole through via joins the two USB layers with zero XY length.
        check(len(via[n]) == 1, "Unexpected USB topology")
        v = via[n][0]
        branch = walk(n, traces, v, pcb.F_Cu)
        paths.append((graph, graph[(v,pcb.B_Cu)], branch))
    for ref, plus, minus in [("J2","A6","A7"), ("J2","B6","B7"), ("J5","3","4")]:
        dp, dn = [g[(pad(ref, num),pcb.B_Cu)] if ref=="J2" else prefix+tail[(pad(ref,num),pcb.F_Cu)]
                  for (g,prefix,tail),num in zip(paths,(plus,minus))]
        print("%s %s/%s D+ %.5f, D- %.5f, skew %.5f mm" % (ref,plus,minus,dp,dn,abs(dp-dn)))
        if not args.measure:
            check(abs(dp-dn) < .25, "USB XY length difference")


if __name__ == "__main__":
    main()
