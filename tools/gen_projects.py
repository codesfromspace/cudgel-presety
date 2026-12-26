#!/usr/bin/env python3
"""The 16 factory projects -> engine/vs_projects.h. Edit here, then run this.

Rhythms: 16 steps, x = hit. Notes: a scale degree 0-f for every step.
Sounds: TRACK.PARAM=value over the dirty or the tame kit; F.x is an effect.
Tracks: K kick S snare B bass H closed hat O open hat T tom Y 2OSC M stomp.
LFOs: track, sound entry (page * 4 + knob, from 1), rate, depth, shape."""
import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent
h = (R / "engine/vs_engine.h").read_text()
def enum(name):
    b = re.sub(r"/\*.*?\*/", "", re.search(r"enum %s \{(.*?)\};" % name, h, re.S).group(1), flags=re.S)
    return {n: i for i, n in enumerate(x.strip() for x in b.split(",") if x.strip())}
P, F = enum("vs_param"), enum("vs_mparam")
KEYS = "C C# D D# E F F# G G# A A# B".split()
SC = "MINOR PHRYGIAN LOCRIAN DORIAN HARM PHRDOM MAJOR PENTA CHROMA".split()
# name, tempo, swing, key, scale, tame kit?; kick A/B, snare, closed, open, tom, stomp, accents, bass A/B, 2OSC A/B; bass notes, 2OSC notes; sound; LFOs
PROJECTS = [
 ("RUST PRAYER", 92, 0, "E", "PHRYGIAN", 0,
  "x...x...x...x... x...x...x..x..x. ....x.......x... xx.xxx.xxx.xxx.x ..x...x...x...x. .......x..x...x. ......x.......x. x...x...x...x... .xx.xx.xx.xx.xxx x.xxx.x.x.xxx.x. x.....x..x...... x..x..x.....x...",
  "00000007011000e5 7000005003000000", "F.DRIVE=22 B.TONE=34", [("B",9,6,84,0),("Y",21,4,94,1)]),
 ("CONCRETE", 134, 0, "A", "MINOR", 0,
  "x...x...x...x... x...x...x.x.x... ....x.......x... x.x.x.x.x.x.x.x. ..x...x...x...x. ...x..x....x.... ..........x..... x...x...x...x... ..x...x...x..xx. .xxx.xxx.xxx.xxx x............... ...x.....x......",
  "0000000000000320 0002000004000000", "K.DECAY=84 K.DRIVE=88 K.VRB=18 S.LEVEL=70 S.DECAY=48 B.NZTYPE=0 B.TONE=28 B.DUCK=110 B.PAMT=80 T.TUNE=26 Y.GATE=70 Y.TONE=54 F.RVSIZE=100 F.DRIVE=34 F.OUT=88", [("H",2,2,82,0),("Y",9,6,96,0)]),
 ("NIGHT TRAM", 124, 14, "D", "DORIAN", 1,
  "x...x...x...x... x...x...x...x..x ....x.......x... ..x...x...x...x. ..x...x...x...x. ......x..x.....x ...........x.... ....x.......x... x..x..x...x..x.. ..xx..x...xx..x. ..x....x..x..... x.....x.........",
  "000000300000b000 4000000400500000", "K.DECAY=82 K.DRIVE=40 S.LEVEL=62 S.DECAY=40 S.VRB=70 H.LEVEL=58 O.LEVEL=50 B.NZTYPE=0 B.SUB=60 B.TONE=48 Y.DECAY=52 Y.TONE=50 Y.PAMT=88 Y.INDEX=74 Y.DLY=100 Y.VRB=80 Y.CHO=40 T.DLY=60 F.DLTIME=80 F.DLFDBK=92 F.DLTONE=58 F.OUT=127 F.DRIVE=22", [("Y",9,6,86,0),("Y",34,5,100,0)]),
 ("WET CELLAR", 72, 22, "G", "MINOR", 1,
  "x.........x..... x......x..x..... ........x....... x.xx..x.x.xx..x. ......x.......x. ..........x..x.. ...x............ x.......x....... x..x....x..x..x. x.....xx..x..... ..x...x...x...x. ....x.......x...",
  "0004000000030050 2020202020202020", "K.DECAY=98 S.DECAY=72 S.VRB=100 S.DLY=70 B.NZTYPE=0 B.SUB=80 B.TONE=40 B.DECAY=96 B.CHOKE=0 Y.DECAY=40 Y.NZTYPE=127 Y.TONE=58 Y.DLY=110 Y.VRB=60 H.LEVEL=60 F.DLFDBK=104 F.DLTONE=44 F.DLDIRT=60 F.RVSIZE=118 F.OUT=127 F.DRIVE=16", [("B",9,5,78,0),("H",34,3,100,1)]),
 ("SILO", 60, 0, "C", "PHRYGIAN", 0,
  "x............... x.........x..... ........x....... ..............x. ......x......... ....x......x.... ............x... x............... x............... x.......x....... x............... x.....x.........",
  "0000000010000000 0000005000000000", "K.TUNE=12 K.DECAY=118 S.DECAY=96 S.VRB=127 S.LEVEL=74 B.HOLD=30 B.DECAY=120 B.CLICK=110 B.NZTONE=104 B.GATE=127 B.TONE=30 Y.HOLD=44 Y.DECAY=120 Y.CLICK=110 Y.NZTONE=112 Y.GATE=127 Y.TONE=52 Y.FMDEC=22 Y.VRB=100 T.DECAY=100 T.VRB=100 M.VRB=110 F.RVSIZE=124 F.RVDAMP=70 F.OUT=90", [("B",9,7,90,0),("Y",21,6,100,0),("Y",34,5,96,1)]),
 ("BONE DANCE", 138, 0, "F", "MINOR", 0,
  "x..x..x...x..... x.....x...xx..x. ....x.......x... x.x.xxx.x.x.xxx. ......x.......x. ...x...x..x..x.x .x.......x...... x...x...x...x... x..x..x.x..x..x. x.x..x.xx.x..x.x x..x..x......... ....x..x..x..x..",
  "0000003070003050 7005003000070050", "K.DECAY=64 K.PDEC=54 S.DECAY=52 S.VRB=40 B.NZTYPE=127 B.TONE=38 B.PDEC=48 T.DECAY=52 T.TUNE=52 Y.DECAY=44 M.DECAY=40 F.OUT=122", [("B",9,3,82,1),("M",1,1,78,4)]),
 ("PISTON 9", 136, 0, "A", "PHRYGIAN", 0,
  "x...x...x...x... x...x...x...x.x. ....x.......x... ..x...x...x...xx ..x...x...x...x. ............x.xx ....x.......x... ..x..x...x..x... xxxxxxxxxxxxxxxx x.xx.xxxx.xx.xxx x............... ..x.....x.......",
  "0070010c00800317 0010000000500000", "K.DECAY=74 S.LEVEL=74 B.NZTYPE=64 B.SUB=20 B.TUNE=54 B.TONE=30 B.RES=116 B.PAMT=112 B.PDEC=50 B.PUNCH=90 B.DECAY=62 B.DRIVE=78 B.DLY=24 Y.LEVEL=64 M.LEVEL=70 F.DLFDBK=60", [("B",9,7,98,1),("B",10,6,72,0)]),
 ("COLD WARD", 110, 0, "D", "MINOR", 1,
  "x.......x....... x.....x.x....... ....x.......x... x.x.x.x.x.x.x.x. ..............x. .............xx. ......x......... x...x...x...x... x.x.x.x.x.x.x.x. xxx.xxx.xxx.xxx. x...x...x.x..... x..x..x...x...x.",
  "0000000055553333 7000500040203000", "S.VRB=80 S.NOISE=100 B.NZTYPE=127 B.SUB=30 B.TONE=52 B.CHO=60 Y.NZTYPE=64 Y.INDEX=96 Y.FMDEC=26 Y.TONE=70 Y.CLICK=70 Y.CHO=100 Y.VRB=70 Y.DLY=40 F.CHRATE=36 F.RVGATE=60 F.OUT=127 F.DRIVE=12", [("Y",9,5,80,0)]),
 ("FOG HORN", 50, 0, "C#", "LOCRIAN", 0,
  "x............... x......x........ ............x... x.......x....... ..........x..... ......x......... ..x............. x............... x............... x...........x... x.......x....... x...x...........",
  "0000000000003000 0000400020000000", "K.TUNE=8 K.DECAY=122 K.DRIVE=96 S.DECAY=110 S.VRB=127 S.LEVEL=60 B.NZTYPE=64 B.HOLD=40 B.DECAY=124 B.CLICK=120 B.NZTONE=112 B.GATE=127 B.TONE=24 B.RES=100 Y.HOLD=54 Y.DECAY=124 Y.CLICK=120 Y.NZTONE=116 Y.GATE=127 Y.INDEX=60 Y.TONE=44 Y.CHO=100 Y.VRB=120 Y.DLY=90 M.DECAY=100 M.VRB=127 H.LEVEL=44 H.VRB=100 F.DLFDBK=108 F.DLDIRT=90 F.RVSIZE=127 F.OUT=92", [("B",9,7,96,1),("Y",9,6,88,0),("Y",21,7,104,1)]),
 ("WASP NEST", 168, 0, "E", "CHROMA", 0,
  "x...x...x...x... x.x.x...x.x.xxx. ....x.......x... x.xxx.xxx.xxx.xx ..x...x...x...x. ..x..x..x..x..xx ..x.x...x..x..x. x...x...x...x... ..x...x...x...x. xx.xx.xxxx.xx.xx x..x..x..x..x..x x...............",
  "00100010006001d1 0106017016010601", "K.DRIVE=118 K.DTYPE=30 K.DECAY=78 K.CLICK=110 S.DRIVE=100 B.DRIVE=100 B.DTYPE=100 M.NZTYPE=64 M.RATE=60 Y.DECAY=40 Y.BITS=70 F.DRIVE=60 F.OUT=76", [("M",1,0,96,4),("Y",21,1,100,4)]),
 ("SLOW KNIFE", 84, 34, "B", "HARM", 1,
  "x......x..x..... x..x......x..... ....x.......x... x.x.x.xxx.x.x.x. ..........x..... .............x.x ......x......... ....x.......x... x......x..x..x.. x..x...x..x..... x.......x..x.... ....x...x.......",
  "0000000400300600 7000000060050000", "K.DECAY=80 K.BITS=30 S.DECAY=60 S.BITS=44 S.VRB=60 H.RATE=30 H.LEVEL=62 B.NZTYPE=0 B.SUB=50 B.TONE=50 Y.NZTYPE=127 Y.TONE=52 Y.DLY=70 Y.VRB=90 Y.CHO=50 F.BITS=34 F.TONE=96 F.OUT=127 F.DRIVE=30", [("Y",2,7,65,0),("Y",9,6,82,0)]),
 ("TIN CHOIR", 100, 8, "G", "PHRDOM", 1,
  "x.....x...x..... x..x..x...x..x.. ....x.......x... x..x..x.x..x..x. .....x.......x.. x..x..x..x..x... ..x..x..x..x..x. x.....x.....x... x.....x...x..... x..x..x..x..x... x.x.xx.x.x.x.xx. x..x..x..x..x.x.",
  "0000000000100500 7084540320143230", "T.TUNE=64 T.DECAY=64 T.FDBK=10 T.INDEX=74 T.RATIO=44 T.VRB=60 M.BITS=0 M.RATE=0 M.DRIVE=30 M.RATIO=84 M.INDEX=70 M.FDBK=20 M.NOISE=20 M.VRB=70 Y.DECAY=50 Y.BITS=50 Y.VRB=70 Y.DLY=60 S.VRB=70 F.OUT=127 F.DRIVE=16", [("Y",21,5,88,0),("M",34,3,100,0)]),
 ("LAST METRO", 122, 40, "F", "DORIAN", 1,
  "x...x...x...x... x...x...x...x... ....x.......x... x.x.x.xxx.x.x.x. ..x...x...x...x. .......x......x. ...x......x..... ....x.......x... x.....xx..x..... ..x..x....x..x.. ..x..x....x..... x......x..x.....",
  "000000370040b200 4040020040300000", "K.DECAY=74 K.DRIVE=30 K.TONE=80 S.LEVEL=58 S.DECAY=44 S.RATE=24 S.VRB=60 H.LEVEL=52 O.LEVEL=46 O.TONE=90 B.NZTYPE=0 B.SUB=40 B.TONE=52 Y.NZTYPE=64 Y.INDEX=81 Y.TONE=46 Y.PAMT=82 Y.DECAY=60 Y.CHO=90 Y.DLY=80 Y.VRB=80 M.LEVEL=50 M.VRB=60 F.DLFDBK=80 F.DLTONE=50 F.BITS=28 F.TONE=92 F.OUT=127 F.DRIVE=26", [("Y",9,7,82,0),("Y",34,6,88,0)]),
 ("BROKEN LIFT", 172, 0, "D#", "MINOR", 0,
  "x.........x..... x..x......x..... ....x..x.x..x... x.x.x.x.x.x.x.x. ......x.......x. ..............xx ...........x.... ....x.......x... x.........x..... x.....x...x..x.. x............... x.....x.........",
  "0000003000500700 7000003000000000", "K.DECAY=60 S.DECAY=48 S.VRB=36 S.TUNE=70 B.NZTYPE=64 B.SUB=80 B.DECAY=104 B.CLICK=100 B.GATE=110 B.TONE=36 B.RES=70 Y.HOLD=24 Y.CLICK=90 Y.NZTONE=98 Y.GATE=127 Y.VRB=90 Y.TONE=60 F.OUT=100", [("B",9,2,92,0),("Y",34,5,90,0)]),
 ("MAGNETIC", 118, 0, "C", "CHROMA", 1,
  "x...x...x...x... x..x..x..x..x... ............x... .x.x.xx..x.x.xx. ..x.......x..... ..x..x.....x.... x....x..x....... x....x....x..... x..x....x..x.... ...x..x...x..x.. ....x......x.... .x......x.....x.",
  "0000000000030001 0000600000010000", "K.DECAY=62 K.DRIVE=34 S.DECAY=26 S.TUNE=80 H.DECAY=22 O.DECAY=44 T.DECAY=36 T.TUNE=60 M.DECAY=30 M.RATE=50 M.DLY=60 B.NZTYPE=0 B.DECAY=50 B.TONE=60 Y.DECAY=30 Y.BITS=44 Y.DLY=90 F.DLTIME=52 F.DLFDBK=76 F.OUT=127 F.DRIVE=34", [("M",1,1,90,4),("H",34,0,104,4),("T",1,2,76,4)]),
 ("SCRAPYARD", 96, 0, "E", "LOCRIAN", 0,
  "x..x....x.x..... x.x...x.x..x..x. ....x.......x..x x.xx.xx.x.xx.xx. ...x......x..... ..x...xx....x.x. x..x..x...x..x.. x.......x....... x.x.x..xx.x.x..x xx..xx..xx..xx.. x.....x......... x..x............",
  "0000000410000604 4000001000000000", "K.BITS=60 K.DRIVE=110 S.BITS=70 S.RATE=50 B.DRIVE=100 B.DTYPE=70 B.BITS=60 B.RATE=30 T.DTYPE=100 M.RATE=80 M.VRB=80 Y.BITS=90 F.DRIVE=50 F.BITS=50 F.OUT=84", [("M",1,0,100,4),("T",1,1,84,4),("B",9,4,90,2)]),
]
def b(v): assert 0 <= v <= 255, v; return v
def mask(s): assert len(s) == 16 and set(s) <= set("x."), s; return sum(1 << i for i, c in enumerate(s) if c == "x")
def notes(s): assert len(s) == 16, s; v = [int(c, 16) for c in s]; return [v[i] | v[i + 1] << 4 for i in range(0, 16, 2)]
out = ["/* Made by tools/gen_projects.py: edit that. */", "static const struct factory factory[VS_SLOTS] = {"]
snd = []
assert len(PROJECTS) == 16
for n, bpm, sw, key, sc, tame, r, nt, s, lf in PROJECTS:
    bn, yn = nt.split()
    ms = r.split(); assert len(ms) == 12 and len(n) <= 12, n
    start = len(snd)
    for x in s.split():
        k, v = x.split("="); t, p = k.split(".")
        idx = F["VS_M_" + p] if t == "F" else "KSBHOTYM".index(t) * len([q for q in P if q != "VS_NPARAM"]) + P["VS_" + p]
        idx += 288 if t == "F" else 0
        assert idx < 288 + 20 and 0 <= int(v) <= 127, x
        snd.append((idx, int(v)))
    ls = [["KSBHOTYM".index(a) << 1, d, rt, dp, sh] for a, d, rt, dp, sh in lf]
    seen = set()
    for l in ls:
        if l[0] in seen: l[0] |= 1
        assert l[0] not in seen; seen.add(l[0])
    ls += [[0, 0, 0, 0, 0]] * (3 - len(ls))
    out.append(' { "%s", { %d, %d, %d, %d }, %d, %d, { %s },\n   { { %s }, { %s } }, { %s } },' % (
        n.ljust(12), bpm, sw, KEYS.index(key), SC.index(sc), tame, len(snd) - start,
        ", ".join("0x%04x" % mask(m) for m in ms), ", ".join(map(str, notes(bn))), ", ".join(map(str, notes(yn))),
        ", ".join("{ %s }" % ", ".join(map(str, map(b, l))) for l in ls)))
out.append("};")
# a sound setting is 16 bits: the value low, the byte it sets in the state above it
out.append("static const uint16_t factory_sound[] = {")
row = ["0x%04x" % (i << 7 | v) for i, v in snd]
out += ["    " + ", ".join(row[i:i + 12]) + "," for i in range(0, len(row), 12)] + ["};"]
(R / "engine/vs_projects.h").write_text("\n".join(out) + "\n")
print(len(snd), "settings")
