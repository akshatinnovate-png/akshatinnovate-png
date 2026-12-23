"""Drawing kit for the night train: fonts, text, sky, scenery and motion.

Every picture is 800 wide. Text never goes below 26 units, so it can still be
read on a phone. Each picture carries only the letters it uses.
"""
import base64, functools, io, math, pathlib, random
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = pathlib.Path(__file__).resolve().parent
W = 800
FACES = {  # css name: (files, axes)
    "R": (["rozha", "rozha-ext"], None),
    "A": (["anek", "anek-ext"], dict(wght=500, wdth=100)),
    "B": (["anek", "anek-ext"], dict(wght=750, wdth=88)),
    "D": (["anek-deva"], dict(wght=750, wdth=100)),
    "V": (["vt"], None),
}
NIGHT, INK, CREAM, YEL, AMBER, RED = "#0A0F2B", "#14132B", "#FFF4DC", "#FFCB1F", "#FFB347", "#E0303A"
# what the sky looks like through the journey, 0 = midnight, 1 = sunrise
SKY = [(0, "#070B22", "#1A1F55"), (.35, "#0E1240", "#3A2A72"), (.6, "#241C5C", "#8A3B7C"), (.8, "#4A2A72", "#F0716A"), (1, "#7A4C9C", "#FFC46B")]


@functools.lru_cache(None)
def font(name, i):
    files, axes = FACES[name]
    f = TTFont(HERE / "fonts" / f"{files[i]}.woff2")
    return instancer.instantiateVariableFont(f, {k: v for k, v in axes.items()}) if axes else f


def face_css(used):
    out = []
    for name, chars in used.items():
        left = set(map(ord, chars))
        for i in range(len(FACES[name][0])):
            f = font(name, i)
            have = left & set(f.getBestCmap())
            if not have:
                continue
            left -= have
            buf = io.BytesIO(); f.save(buf); buf.seek(0)
            g = TTFont(buf)
            o = subset.Options(); o.flavor = "woff2"; o.layout_features = ["*"]; o.hinting = False; o.notdef_outline = True
            s = subset.Subsetter(o); s.populate(unicodes=have | {32}); s.subset(g)
            b = io.BytesIO(); g.flavor = "woff2"; g.save(b)
            rng = ",".join(f"U+{c:X}" for c in sorted(have))
            out.append(f"@font-face{{font-family:{name};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()}) format('woff2');unicode-range:{rng}}}")
        if left - {32, 0x200c, 0x200d}:
            raise SystemExit(f"font {name} lacks {[chr(c) for c in left]}")
    return "".join(out)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lerp_hex(a, b, k):
    A, B = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * k):02X}" for x, y in zip(A, B))


def sky(k):
    for (a, t1, b1), (b, t2, b2) in zip(SKY, SKY[1:]):
        if k <= b:
            q = (k - a) / (b - a)
            return lerp_hex(t1, t2, q), lerp_hex(b1, b2, q)
    return SKY[-1][1:]


class Pic:
    """One picture. Keeps track of letters, definitions and animation styles."""

    def __init__(self, h, title, seed=1, bg=NIGHT, w=W):
        self.w, self.h, self.title, self.r = w, h, title, random.Random(seed)
        self.body, self.defs, self.css, self.used, self.n = [], [], [], {}, 0
        self.add(f'<rect width="{w}" height="{h}" fill="{bg}"/>')

    def id(self):
        self.n += 1
        return f"i{self.n}"

    def add(self, *s):
        self.body += s
        return self

    def grad(self, *stops, x2=0, y2=1):
        i = self.id()
        self.defs.append(f'<linearGradient id="{i}" x2="{x2}" y2="{y2}">' + "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in ((*s, 1)[:3] for s in stops)) + "</linearGradient>")
        return f"url(#{i})"

    def glow(self, colour, strength=1):
        i = self.id()
        self.defs.append(f'<radialGradient id="{i}"><stop offset="0" stop-color="{colour}" stop-opacity="{strength}"/><stop offset=".35" stop-color="{colour}" stop-opacity="{strength * .38:.2f}"/><stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient>')
        return f"url(#{i})"

    def clip(self, shape):
        i = self.id()
        self.defs.append(f'<clipPath id="{i}">{shape}</clipPath>')
        return f"url(#{i})"

    def anim(self, frames, dur, how="linear infinite", delay=0, fast=False, origin=None):
        """Returns a class that plays `frames`. `fast` ones rest when the reader asks for less motion."""
        i = self.id()
        self.css.append(f"@keyframes {i}{{{frames}}}.{i}{{animation:{i} {dur}s {how};animation-delay:{delay}s;{f'transform-box:fill-box;transform-origin:{origin};' if origin else ''}}}")
        if fast:
            self.css.append(f"@media(prefers-reduced-motion:reduce){{.{i}{{animation:none}}}}")
        return i

    def enter(self, frm, dur=.7, delay=0, ease="cubic-bezier(.2,1.2,.4,1)", origin=None):
        """An entrance. The resting state is the finished picture, so nothing can stay hidden."""
        return self.anim(f"from{{{frm}}}", dur, f"{ease} backwards", delay, origin=origin)

    def text(self, x, y, s, size, face="A", fill=CREAM, anchor="start", cls="", extra=""):
        self.used[face] = self.used.get(face, "") + s
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        return f'<text x="{x}" y="{y}" font-family="{face},{'Georgia,serif' if face == 'R' else 'monospace' if face == 'V' else 'sans-serif'}" font-size="{size}" fill="{fill}"{a}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} {extra}>{esc(s)}</text>'

    def width(self, s, size, face="A"):
        t = 0
        for ch in s:
            for i in range(len(FACES[face][0])):
                f = font(face, i); g = f.getBestCmap().get(ord(ch))
                if g:
                    t += f["hmtx"][g][0] / f["head"].unitsPerEm; break
        return t * size

    def wrap(self, s, size, width, face="A"):
        lines, cur = [], ""
        for w in s.split():
            n = (cur + " " + w).strip()
            if cur and self.width(n, size, face) > width:
                lines.append(cur); cur = w
            else:
                cur = n
        return lines + [cur]

    def para(self, x, y, s, size, width, face="A", fill=CREAM, lead=1.32, anchor="start", cls=""):
        ls = self.wrap(s, size, width, face)
        self.add(*(self.text(x, y + i * size * lead, l, size, face, fill, anchor, cls) for i, l in enumerate(ls)))
        return y + len(ls) * size * lead

    def fit(self, s, size, width, face="R"):
        return min(size, size * width / self.width(s, size, face))

    # ---- scenery -----------------------------------------------------------
    def sky(self, k, h, y=0, x=0, w=None):
        a, b = sky(k)
        self.add(f'<rect x="{x}" y="{y}" width="{w or self.w}" height="{h}" fill="{self.grad((0, a), (1, b))}"/>')

    def stars(self, n, h, y=0, x=0, w=None, op=1):
        tw = [self.anim("50%{opacity:.15}", d, "ease-in-out infinite", -d / 2) for d in (3.1, 4.7, 6.3)]
        o = []
        for i in range(n):
            r = self.r.choice([.9, 1.1, 1.4, 1.4, 2.1])
            o.append(f'<circle cx="{x + self.r.random() * (w or self.w):.0f}" cy="{y + self.r.random() ** 1.3 * h:.0f}" r="{r}"{f" class={chr(34)}{self.r.choice(tw)}{chr(34)}" if i % 3 == 0 else f" opacity={chr(34)}{self.r.uniform(.35, .95):.2f}{chr(34)}"}/>')
        self.add(f'<g fill="#fff" opacity="{op}">' + "".join(o) + "</g>")

    def ridge(self, base, amp, seed, span=1000, bumps=5):
        """A skyline that joins up with itself, so it can roll past for ever."""
        r = random.Random(seed); ph = [(r.randint(1, bumps), r.random() * 6.28, r.uniform(.4, 1)) for _ in range(4)]
        pts = [(x, base - amp * sum(a * math.sin(x / span * 6.2832 * f + p) for f, p, a in ph) / 2.4) for x in range(0, span + 1, 25)]
        return " ".join(f"{x},{y:.0f}" for x, y in pts), pts

    def roll(self, inner, span, dur, fast=True):
        c = self.anim(f"to{{transform:translateX(-{span}px)}}", dur, fast=fast)
        return f'<g class="{c}">{inner}<g transform="translate({span})">{inner}</g></g>'

    def hills(self, base, amp, colour, dur, seed, bottom, span=1000):
        p, _ = self.ridge(base, amp, seed, span)
        return self.roll(f'<path d="M0 {bottom}L{p} {span} {bottom}Z" fill="{colour}"/>', span, dur)

    def smoke(self, x, y, colour="#C9C4E8", n=4, size=20, dur=9, rise=120, drift=90):
        o = []
        for i in range(n):
            c = self.anim(f"0%{{transform:translate(0,0) scale(.3);opacity:0}}15%{{opacity:.5}}100%{{transform:translate({drift}px,-{rise}px) scale(2.4);opacity:0}}", dur, "linear infinite", -dur * i / n, origin="50% 50%")
            o.append(f'<circle cx="{x}" cy="{y}" r="{size}" fill="{colour}" opacity="0" class="{c}"/>')
        return "".join(o)

    def rails(self, y, speed=.5, colour="#3A3558"):
        """Track seen from the side. The sleepers rush past."""
        s = "".join(f'<rect x="{x}" y="{y + 9}" width="34" height="9" rx="2"/>' for x in range(0, 880, 80))
        c = self.anim("to{transform:translateX(-80px)}", speed, fast=True)
        self.add(f'<g fill="{colour}" class="{c}">{s}</g><rect y="{y}" width="{self.w}" height="8" fill="#B9B4D6"/><rect y="{y}" width="{self.w}" height="2.500" fill="#fff"/>')

    def wheel(self, x, y, r=26, dur=1.1):
        c = self.anim("to{transform:rotate(-360deg)}", dur, fast=True, origin="50% 50%")
        sp = "".join(f'<path d="M{x} {y}L{x + math.cos(a) * (r - 6):.1f} {y + math.sin(a) * (r - 6):.1f}"/>' for a in [i * math.pi / 3 for i in range(6)])
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#23203C"/><g class="{c}"><circle cx="{x}" cy="{y}" r="{r - 4}" fill="none" stroke="#8D88B4" stroke-width="4"/><g stroke="#8D88B4" stroke-width="4">{sp}</g></g><circle cx="{x}" cy="{y}" r="6" fill="#D9D5F2"/>'

    def boy(self, x, y, s=1, pose="stand", shirt="#8C93B8"):
        """The passenger. Glasses, backpack, always looking at what comes next."""
        bag = f'<rect x="13" y="58" width="24" height="44" rx="9" fill="{RED}"/><path d="M19 74h13" stroke="#8E1622" stroke-width="4"/>'
        head = '<path d="M-17 31v-9q2-20 19-20 18 0 18 20v9q0 17-18 17-19 0-19-17Z" fill="#D99A6C"/><path d="M-19 27Q-24 3-6-3 8-9 18-1q10 7 5 30l-5-2q1-14-5-17-14 7-29 3-3 6-3 14Z" fill="#17142A"/><g fill="none" stroke="#17142A" stroke-width="2.600"><circle cx="-9" cy="27" r="6.500"/><circle cx="7" cy="27" r="6.500"/><path d="M-2.500 27h3M13 26l7-1"/></g>'
        body = f'<path d="M-15 54q17-9 34 0l3 48h-39Z" fill="{shirt}"/><path d="M-12 58l-7 35" stroke="{shirt}" stroke-width="10" stroke-linecap="round"/>'
        legs = '<path d="M-9 102v44M10 102v44" stroke="#2B2850" stroke-width="13" stroke-linecap="round"/><path d="M-19 151h14M3 151h14" stroke="#F4F1FF" stroke-width="8" stroke-linecap="round"/>'
        br = self.anim("50%{transform:translateY(1.6px)}", 3.4, "ease-in-out infinite")
        return f'<g transform="translate({x} {y}) scale({s})">{legs}<g class="{br}">{bag}{body}{head}</g></g>'

    def out(self):
        css = face_css(self.used) + "".join(self.css)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img"><title>{esc(self.title)}</title>'
                f'<style>{css}</style><defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>')
