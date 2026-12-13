"""Build the V3 visual STEP models with CadQuery 2.6.1. Units are mm.

XY is the component side with +Y up. Z=0 is the seating plane.
Terminal detail, moulding, colours, windows and contact reliefs are illustrative.
See README.md in this directory for references and limitations.
"""
from pathlib import Path
import cadquery as cq

OUT = Path(__file__).resolve().parent
INK = '#282b31'
RESIN = '#3e4247'
METAL = '#b9b8b3'
NICKEL = '#d1d4d9'
GOLD = '#dfab42'
IVORY = '#eae6d4'
DARK = '#151820'


def box(x, y, z, width, depth, height, radius=0):
    p = cq.Workplane('XY').box(width, depth, height, centered=(True, True, False))
    if radius:
        p = p.edges('|Z').fillet(radius)
    return p.translate((x, y, z))


def disk(x, y, z, radius, height):
    return cq.Workplane('XY').circle(radius).extrude(height).translate((x, y, z))


class Model:
    def __init__(self, name):
        self.name = name
        self.parts = cq.Assembly(name=name)

    def add(self, name, solid, color):
        assert solid.val().isValid(), name
        self.parts.add(solid, name=name, color=cq.Color(*(v / 255 for v in bytes.fromhex(color[1:]))))

    def save(self):
        file = OUT / (self.name + '.step')
        self.parts.export(str(file), mode='default', write_pcurves=False)
        lines = file.read_bytes().splitlines()
        file.write_bytes(b"\n".join(line.rstrip() for line in lines) + b"\n")
        shape = cq.importers.importStep(str(file)).val()
        bb = shape.BoundingBox()
        print(self.name, len(shape.Solids()), *(round(v, 4) for v in
              (bb.xlen, bb.ylen, bb.zmin, bb.zmax)))
        assert shape.isValid() and abs(bb.zmin - (-1.6 if self.name.startswith('PR5') else 0)) < 0.001


def chip(name, width, depth, height, pin_count, slug, ends=True):
    m = Model(name)
    z = 0.065
    body = box(0, 0, z, width, depth, height-z, .045).edges('>Z').chamfer(.025)
    x, y = -.5*width+.35, .5*depth-.35
    body = body.cut(disk(x, y, height-.022, .12, .06))
    m.add('Mould', body, INK)
    m.add('Index', disk(x, y, height-.022, .116, .012), '#aaa9a2')
    for side in [-1, 1]:
        for i in range(pin_count):
            y = (i - (pin_count-1)/2)*.5
            m.add(f'X{side}_{i}', box(side*(width/2-.195), y, 0, .39, .23, z, .02), METAL)
            if ends:
                m.add(f'Y{side}_{i}', box(y, side*(depth/2-.195), 0, .23, .39, z, .02), METAL)
    copper = box(0, 0, 0, *slug, z)
    if not ends:
        for side in [-1, 1]:
            for x in (-.69, -.23, .23, .69):
                copper = copper.union(box(x, 1.7*side, 0, .2, .6, z))
    m.add('Thermal', copper, METAL)
    m.save()


def socket():
    m = Model('OK-F302-31115')
    base = box(0, 0, .055, 10.8, 3.38, .76, .1)
    # Cable enters from +Y. Odd and even SMT tails land on opposite rows.
    base = base.cut(box(0, 1.04, .32, 9.72, 1.8, .36))
    base = base.cut(box(0, -.91, .52, 9.88, 1.69, .55))
    m.add('Housing', base, IVORY)
    m.add('Lock', box(0, -.84, .55, 9.78, 1.59, .45, .065).edges('>Z').chamfer(.055), INK)
    m.add('Bar', box(0, .18, .815, 9.83, .34, .15, .03), IVORY)
    for i in range(31):
        x = (i-15)*.3
        sign = 1 if i%2 == 0 else -1
        m.add(f'Tail{i+1}', box(x, sign*1.42, 0, .15, .56, .055), GOLD)
        m.add(f'Contact{i+1}', box(x, .93, .32, .12, 1.39, .07), GOLD)
        if sign < 0:
            m.add(f'Latch{i+1}', box(x, -.145, .974, .13, .19, .026), METAL)
    for side in [-1, 1]:
        m.add(f'End{side}', box(5.13*side, -.91, .815, .33, 1.31, .09, .05), METAL)
    m.add('Index', disk(-4.5, 1.32, .815, .12, .012), RESIN)
    m.save()


def magnetic():
    m = Model('PR5L2820-NP-C-F')

    def capsule(w, h, z, dz):
        return cq.Workplane('XY').slot2D(w, h).extrude(dz).translate((0, 0, z))

    base = capsule(20.2, 6.46, 0, .6)
    base = base.union(box(0, -3.19, 0, 2, .48, .6))
    flange = capsule(21.2, 6.86, .6, 1.2).edges('>Z').fillet(.105)
    rim = capsule(20.2, 4.75, 1.8, 1).edges('>Z').fillet(.105)
    housing = base.union(flange).union(rim)
    for idx, x in enumerate((-7.32, 7.32)):
        housing = housing.cut(disk(x, 0, 2.52, 2.04, .48))
        m.add(f'Magnet{idx}', disk(x, 0, 2.52, 2, .28).edges('>Z').chamfer(.07), NICKEL)
    for idx, x in enumerate((-3.81, -1.27, 1.27, 3.81)):
        housing = housing.cut(disk(x, 0, 2.56, .88, .35)).cut(disk(x, 0, -.1, .35, 2.8))
        pin = disk(x, 0, -1.6, .35, 4.16).union(disk(x, 0, 2.56, .80, .24).edges('>Z').fillet(.06))
        m.add(f'Pin{idx+1}', pin, GOLD)
    m.add('Insulator', housing, '#262932')
    m.save()


def sensor(name, size, height, xs, ys, hole, color):
    m = Model(name)
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            m.add(f'Pad{i}_{j}', box(x, y, 0, .3, .28, .065), GOLD)
    body = box(0, 0, .065, size, size, height-.065, .045)
    body = body.cut(disk(0, 0, height-.12, hole, .14))
    body = body.cut(disk(xs[0]*.83, ys[0], height-.01, .073, .02))
    m.add('Body', body, color)
    m.add('Window', disk(0, 0, height-.12, hole*.97, .045), '#142335')
    m.add('Index', disk(xs[0]*.83, ys[0], height-.01, .073, .01), '#bbbbbb')
    m.save()


def tof():
    m = Model('VL53L0X')
    m.add('Substrate', box(0, 0, .06, 4.4, 2.4, .2, .045), '#393640')
    for i, x in enumerate([-1.6, -.8, 0, .8, 1.6]):
        for s in [-1, 1]:
            m.add(f'Pad{i}_{s}', box(x, s*.8, 0, .4, .45, .06), GOLD)
    for s in [-1, 1]:
        m.add(f'PadSide{s}', box(s*1.6, 0, 0, .4, .45, .06), GOLD)
    cap = box(0, 0, .26, 4.34, 2.34, .74, .1).edges('>Z').chamfer(.055)
    for i, (x, r) in enumerate([(-1.465, .2), (1.535, .1)]):
        cap = cap.cut(disk(x, 0, .74, r, .4))
        cap = cap.cut(disk(x, 0, .955, r+.18, .08))
        m.add(f'Lens{i}', disk(x, 0, .74, r*.97, .13), '#3f4d74')
    m.add('Cap', cap.cut(disk(-1.82, .83, .99, .08, .02)), INK)
    m.add('Index', disk(-1.82, .83, .99, .08, .01), METAL)
    m.save()


def led():
    m = Model('WS2812B-2020-V6')
    for s in [-1, 1]:
        for t in [-1, 1]:
            m.add(f'Lead{s}_{t}', box(.75*s, .55*t, 0, .5, .52, .055), METAL)
    shell = box(0, 0, .055, 2, 2, .785, .065).cut(disk(0, 0, .54, .79, .4))
    m.add('Housing', shell.cut(disk(-.82, .82, .83, .075, .02)), IVORY)
    m.add('Diffuser', disk(0, 0, .54, .786, .28), '#d9dace')
    m.add('Index', disk(-.82, .82, .83, .075, .01), RESIN)
    m.save()


if __name__ == '__main__':
    chip('BQ24074RGTR', 3, 3, .95, 4, (1.68, 1.68))
    chip('MAX98357AETE', 3, 3, .75, 4, (1.23, 1.23))
    chip('TPS63021DSJT', 3, 4, .95, 7, (1.58, 2.85), False)
    socket()
    magnetic()
    sensor('SHT40-AD1B-R2', 1.5, .5, [-.60, .60], [.4, -.4], .30, RESIN)
    sensor('VEML6030', 2, .87, [.85, -.85], [-.65, 0, .65], .32, '#544854')
    tof()
    led()
