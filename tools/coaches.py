"""The coaches. One project each, with something going on behind every window."""
import math
from lib import *

W0, H0 = 680, 262  # the window


def loop(p, *k, dur=8, origin=None, how="linear infinite", delay=0):
    return p.anim("".join(k), dur, how, delay, origin=origin)


def on(p, a, b, dur=8):
    """Shown from a% to b% of the loop."""
    return p.anim(f"0%,{a}%{{opacity:0}}{a + 1.5}%,{b}%{{opacity:1}}{min(b + 1.5, 100)}%,100%{{opacity:0}}", dur)


def pop(p, a, b, dur=8):
    return p.anim(f"0%,{a}%{{opacity:0;transform:scale(.3)}}{a + 3}%{{opacity:1;transform:scale(1.12)}}{a + 5}%,{b}%{{opacity:1;transform:scale(1)}}{min(b + 2, 100)}%,100%{{opacity:0;transform:scale(.8)}}", dur, origin="50% 50%")


TICK = '<path d="M-13 1l9 10 18-21" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
CROSS = '<path d="M-11-11l22 22M11-11l-22 22" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'


def face(x, y, s=1, hair="#17142A", skin="#D99A6C", glasses=False, bun=False):
    return (f'<g transform="translate({x} {y}) scale({s})">' + (f'<circle cx="22" cy="-30" r="14" fill="{hair}"/>' if bun else "") + f'<path d="M-34 48q34-26 68 0v22h-68Z" fill="#fff" opacity=".85"/><circle r="29" fill="{skin}"/><path d="M-31 2Q-34-34 0-34T31 2Q22-14 4-16-18-16-31 2Z" fill="{hair}"/><circle cx="-10" cy="4" r="3.200" fill="#17142A"/><circle cx="10" cy="4" r="3.200" fill="#17142A"/><path d="M-8 14q8 7 16 0" stroke="#17142A" stroke-width="3" fill="none" stroke-linecap="round"/>' + ('<g fill="none" stroke="#17142A" stroke-width="2.500"><circle cx="-10" cy="4" r="8"/><circle cx="10" cy="4" r="8"/></g>' if glasses else "") + "</g>")


def sutradhar(p):
    sw = loop(p, "50%{transform:rotate(5deg)}", dur=3, how="ease-in-out infinite", origin="50% 0%"); bar = p.anim("0%,38%{transform:rotate(-62deg)}46%,90%{transform:rotate(0)}100%{transform:rotate(-62deg)}", 8, "cubic-bezier(.3,1.5,.5,1) infinite", origin="100% 50%"); st = pop(p, 47, 90)
    p.add('<path d="M0 0H680V30Q640 60 600 30T520 30 440 30 360 30 280 30 200 30 120 30 40 30 0 30Z" fill="#C5303A"/><rect y="226" width="680" height="36" fill="#6A4122"/>')
    p.add(f'<g class="{sw}"><path d="M150 0L128 120M190 0V96M230 0L262 128" stroke="#E8D7FF" stroke-width="2.500"/><rect x="150" y="96" width="80" height="58" rx="16" fill="#E9ECF8"/><circle cx="174" cy="124" r="8" fill="#2A1A5C"/><circle cx="206" cy="124" r="8" fill="#2A1A5C"/><rect x="158" y="160" width="64" height="56" rx="12" fill="#C9CFEA"/><path d="M158 172L128 124M222 172L262 132M174 216v18M206 216v18" stroke="#C9CFEA" stroke-width="12" stroke-linecap="round"/><circle cx="290" cy="124" r="42" fill="{YEL}"/>', p.text(290, 134, "₹9,000", 27, "B", INK, "middle"), "</g>")
    p.add(f'<rect x="560" y="70" width="86" height="160" rx="8" fill="#E9ECF8"/><path d="M548 76l55-42 55 42Z" fill="#C9CFEA"/>', p.text(603, 122, "BANK", 28, "B", "#2A1A5C", "middle"), f'<path d="M578 140v76M603 140v76M628 140v76" stroke="#2A1A5C" stroke-width="9"/><g class="{bar}"><rect x="356" y="176" width="190" height="18" rx="9" fill="#fff"/><path d="M380 176h30v18h-30zM440 176h30v18h-30zM500 176h30v18h-30z" fill="{RED}"/></g><rect x="534" y="160" width="20" height="70" rx="5" fill="#23203C"/><g class="{st}">', f'<rect x="352" y="84" width="190" height="66" rx="12" fill="{RED}"/>', p.text(447, 112, "limit ₹5,000", 27, "B", "#fff", "middle"), p.text(447, 140, "STOPPED", 28, "B", YEL, "middle"), "</g>")


def kinshield(p):
    ring = p.anim("0%,60%,100%{transform:rotate(0)}10%,30%,50%{transform:rotate(-9deg)}20%,40%{transform:rotate(9deg)}", .9, origin="50% 50%", fast=True)
    p.add(f'<g class="{ring}"><rect x="42" y="56" width="92" height="156" rx="16" fill="#0E0B18"/><rect x="50" y="66" width="76" height="134" rx="8" fill="#3A1420"/><circle cx="88" cy="110" r="21" fill="{RED}"/></g>', p.text(88, 172, "“police”", 26, "B", "#fff", "middle"))
    for i in range(3):
        c = loop(p, "0%{transform:translateX(0);opacity:0}10%{opacity:1}55%{transform:translateX(112px);opacity:1}75%{transform:translate(60px,-60px);opacity:0}100%{opacity:0}", dur=2.4, delay=-i * .8)
        p.add(f'<path d="M156 {112 + i * 26}h34l-9-9m9 9l-9 9" stroke="#FF7A7A" stroke-width="6" fill="none" stroke-linecap="round" class="{c}"/>')
    p.add(f'<path d="M470 14Q560 44 650 44 660 190 470 256 280 190 290 44 380 44 470 14Z" fill="#F2B233"/><path d="M470 32Q556 60 634 60 638 180 470 238 302 180 306 60 384 60 470 32Z" fill="#5A0F20"/>', face(380, 112, 1, glasses=True), face(470, 124, 1.12, "#D8D4E0", bun=True), face(560, 112, 1))
    for x, a in ((380, 22), (560, 40)):
        p.add(f'<g transform="translate({x} 178)"><g class="{pop(p, a, 92)}"><circle r="24" fill="#23A36B"/>{TICK}</g></g>')
    p.add(f'<g transform="translate(470 206)"><g class="{pop(p, 54, 92)}">' , '<rect x="-88" y="-22" width="176" height="42" rx="21" fill="#fff"/>', p.text(0, 9, "₹50,000 safe", 27, "B", "#5A0F20", "middle"), "</g></g>")


def mercury(p):
    p.add(f'<circle cx="180" cy="140" r="170" fill="{p.glow("#F0A41C", .5)}"/><path d="M128 262V196Q104 176 104 150H262Q262 210 236 224V262Z" fill="#FFF4E4"/>')
    tips = [(104, 160, 40, 118, 0), (126, 156, 108, 34, 9), (166, 152, 164, 16, 0), (206, 152, 218, 32, 7), (246, 158, 272, 72, 5)]
    for i, (x, y, X, Y, _) in enumerate(tips):
        c = p.anim("0%,12%{transform:scale(1)}" + "".join(f"{12 + j * 16 + 4}%,{12 + j * 16 + 14}%{{transform:scale({1 if (i * 7 + j * 3) % 5 > 1 else .42})}}" for j in range(5)) + "100%{transform:scale(1)}", 9, "ease-in-out infinite")
        mx, my = (x + X) / 2, (y + Y) / 2
        p.add(f'<g transform="translate({x} {y})"><g class="{c}"><path d="M0 0L{X - x} {Y - y}" stroke="#FFF4E4" stroke-width="32" stroke-linecap="round"/><path d="M0 0L{X - x} {Y - y}" stroke="{RED}" stroke-width="4"/><g fill="{RED}"><circle r="7"/><circle cx="{mx - x}" cy="{my - y}" r="7"/><circle cx="{X - x}" cy="{Y - y}" r="7"/></g></g></g>')
    p.add(f'<path d="M180 240L104 160M180 240L126 156M180 240L166 152M180 240L206 152M180 240L246 158" stroke="{RED}" stroke-width="4"/><circle cx="180" cy="240" r="8" fill="{RED}"/>')
    p.add('<path d="M350 60H630Q650 60 650 80V176Q650 196 630 196H410L356 232 366 196H350Q330 196 330 176V80Q330 60 350 60Z" fill="#fff"/>')
    for j, ch in enumerate("HELLO"):
        p.add(p.text(384 + j * 53, 154, ch, 80, "R", INK, "middle", pop(p, 14 + j * 14, 95, 9)))
    for i in range(4):
        p.add(f'<rect x="{560 + i * 20}" y="214" width="9" height="30" rx="4" fill="#F0A41C" class="{loop(p, "50%{transform:scaleY(.25)}", dur=.7, how="ease-in-out infinite", delay=-i * .17, origin="50% 50%")}"/>')


def reachgrid(p):
    p.add('<rect width="680" height="262" fill="#CFE3A8"/><path d="M0 190Q180 120 340 170T680 90V262H0Z" fill="#B5D387"/><path d="M-10 230Q150 210 220 130T460 120 690 40" fill="none" stroke="#fff" stroke-width="24"/><path d="M-10 230Q150 210 220 130T460 120 690 40" fill="none" stroke="#3E4358" stroke-width="18"/><path d="M-10 230Q150 210 220 130T460 120 690 40" fill="none" stroke="#fff" stroke-width="2.500" stroke-dasharray="14 12"/>')
    c = p.anim("0%,30%{transform:scale(0);opacity:0}50%,92%{transform:scale(1);opacity:1}100%{transform:scale(1);opacity:0}", 8, "cubic-bezier(.2,1,.3,1) infinite", origin="50% 50%")
    p.add(f'<circle cx="370" cy="128" r="190" fill="#F7B41A" opacity=".5" class="{c}"/>')
    for x, y, n in ((90, 120, 3), (240, 60, 2), (500, 190, 4), (600, 110, 2)):
        p.add("".join(f'<path d="M{x + i * 26} {y}v-24l13-12 13 12v24Z" fill="{["#E0303A", "#2C6BD6", "#fff"][i % 3]}" stroke="#14132B" stroke-width="2.500"/>' for i in range(n)))
    p.add(f'<g transform="translate(370 116)"><g class="{pop(p, 22, 93)}"><rect x="-24" y="-66" width="48" height="76" rx="8" fill="#14132B"/><path d="M4-56l-15 26H1l-5 24L13-34H1Z" fill="{YEL}"/><path d="M24-20q18 0 14 26" stroke="#14132B" stroke-width="6" fill="none"/></g></g>')
    p.add('<g><g transform="translate(-22 -26)"><path d="M0 20q0-13 12-13l7-10h17l8 11q9 2 9 12Z" fill="#2C6BD6"/><path d="M15 6l5-7h7v7ZM30-1h5l6 7H30Z" fill="#CFE9FF"/><circle cx="12" cy="21" r="6" fill="#14132B"/><circle cx="39" cy="21" r="6" fill="#14132B"/></g><animateMotion dur="8s" repeatCount="indefinite" path="M-10 230Q150 210 220 130T460 120 690 40"/></g>')


def saathi(p):
    p.add(f'<circle cx="340" cy="150" r="260" fill="{p.glow("#9FE08A", .35)}"/>', face(96, 170, 1.7, "#E4E0EA", bun=True), face(584, 170, 1.7))
    p.add('<path d="M160 40H330Q346 40 346 56V100Q346 116 330 116H206L176 138 180 116H160Q144 116 144 100V56Q144 40 160 40Z" fill="#fff"/>', p.text(245, 92, "नमस्कार", 44, "D", "#0C5A45", "middle"))
    dash = p.anim("to{stroke-dashoffset:-40}", 1); p.add(f'<path d="M250 150Q340 216 430 172" stroke="{YEL}" stroke-width="7" fill="none" stroke-dasharray="4 16" stroke-linecap="round" class="{dash}"/>')
    p.add(f'<g class="{pop(p, 26, 94)}"><path d="M392 92H512Q528 92 528 108V148Q528 164 512 164H510L528 186 482 164H392Q376 164 376 148V108Q376 92 392 92Z" fill="{YEL}"/>', p.text(452, 143, "Hello", 44, "B", "#0C3A2C", "middle"), "</g>")
    h = p.anim("0%{transform:translateY(0) scale(.5);opacity:0}20%{opacity:1}100%{transform:translateY(-90px) scale(1.2);opacity:0}", 3, origin="50% 50%")
    p.add(f'<path d="M340 226q-26-20-16-34 10-9 16 4 6-13 16-4 10 14-16 34Z" fill="#FF6B6B" class="{h}"/>')


def caregraph(p):
    for x, t, al in ((44, "City clinic", "Penicillin"), (356, "Hospital", "None known")):
        p.add(f'<rect x="{x}" y="22" width="280" height="222" rx="8" fill="#fff"/>', p.text(x + 20, 62, t, 32, "R", "#102A66"))
        for i, (k, v) in enumerate((("Blood", "B+"), ("Allergy", al), ("Weight", "61 kg"))):
            y = 106 + i * 50
            if i == 1:
                p.add(f'<rect x="{x + 8}" y="{y - 32}" width="264" height="46" rx="8" fill="#FFD0CC" class="{on(p, 46, 94)}"/>')
            p.add(p.text(x + 20, y, k, 27, "A", "#4A5580"), p.text(x + 262, y, v, 29, "B", "#14132B", "end"))
    m = p.anim("0%{transform:translate(40px,0)}18%{transform:translate(330px,0)}24%{transform:translate(40px,50px)}42%,90%{transform:translate(276px,50px)}100%{transform:translate(40px,0)}", 8, "ease-in-out infinite")
    p.add(f'<g class="{m}"><circle cx="62" cy="96" r="29" fill="#7FB6E8" fill-opacity=".22" stroke="#14132B" stroke-width="9"/><path d="M83 117l30 32" stroke="#14132B" stroke-width="15" stroke-linecap="round"/></g>')
    p.add(f'<g transform="translate(340 212)"><g class="{pop(p, 48, 94)}"><rect x="-140" y="-26" width="280" height="52" rx="26" fill="{RED}"/>', p.text(0, 10, "These don’t match", 30, "B", "#fff", "middle"), "</g></g>")


def aegis(p):
    live = p.anim("0%,34%{opacity:1}36%,58%{opacity:.08}60%{opacity:1}62%{opacity:.3}64%,100%{opacity:1}", 8)
    plug = p.anim("0%,30%{transform:translateX(0)}36%,54%{transform:translateX(-92px)}60%,100%{transform:translateX(0)}", 8, "cubic-bezier(.4,1.4,.5,1) infinite")
    p.add('<g stroke="#F2A24A" stroke-width="7" stroke-linecap="round">' + "".join(f'<path d="M{290 + i * 32} 26v-14M{290 + i * 32} 236v14"/>' for i in range(6)) + "".join(f'<path d="M476 {70 + i * 32}h22"/>' for i in range(5)) + "</g>")
    p.add(f'<path d="M224 132h54" stroke="#C9CCDA" stroke-width="12"/><g class="{plug}"><path d="M-10 132H150" stroke="#E9ECF8" stroke-width="13"/><path d="M146 104h48v56h-48Z" fill="#E9ECF8"/><path d="M194 118h32M194 146h32" stroke="#C9CCDA" stroke-width="8"/></g>')
    p.add(f'<rect x="266" y="26" width="208" height="210" rx="24" fill="#1B2A30"/><g class="{live}"><rect x="280" y="40" width="180" height="182" rx="16" fill="#1F6F78"/><circle cx="336" cy="104" r="13" fill="#fff"/><circle cx="404" cy="104" r="13" fill="#fff"/><path d="M340 134q30 26 60 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    p.add('<g fill="#FFCB1F">' + "".join(f'<rect x="{302 + i * 36}" y="180" width="26" height="26" rx="5"/>' for i in range(4)) + "</g>", p.text(520, 106, "Memory:", 32, "A", "#FFE1C2"), p.text(520, 144, "still here", 36, "B", YEL))


def aqua(p):
    up = p.anim("0%,8%{transform:translateY(74px)}55%,88%{transform:translateY(0)}100%{transform:translateY(74px)}", 8, "ease-in-out infinite")
    p.stars(26, 100, w=680); p.add('<circle cx="600" cy="54" r="24" fill="#FFF6D8"/>', p.text(38, 62, "2:00 am", 44, "V", AMBER))
    p.add("".join(f'<path d="M{x} 262V{262 - h}l{w / 2}-34 {w / 2} 34V262Z" fill="{c}"/><rect x="{x + w / 2 - 14}" y="{282 - h}" width="28" height="26" fill="#FFB347" opacity=".9"/>' for x, w, h, c in ((60, 110, 120, "#4A6FA8"), (200, 90, 150, "#3A5C94"), (320, 120, 110, "#5580BC"), (470, 100, 140, "#3F639D"))))
    wv = "M0 30" + "".join("q20-16 40 0t40 0" for _ in range(11)) + "V170H0Z"
    p.add(f'<g class="{up}"><g class="{loop(p, "to{transform:translateX(-80px)}", dur=2.6)}"><path d="{wv}" transform="translate(0 150)" fill="#38B4E0" opacity=".55"/></g><g class="{loop(p, "from{transform:translateX(-80px)}", dur=3.4)}"><path d="{wv}" transform="translate(0 166)" fill="#1C8BC4" opacity=".85"/></g></g>')
    bell = p.anim("25%{transform:rotate(16deg)}75%{transform:rotate(-16deg)}", .5, origin="50% 0%")
    p.add(f'<g class="{on(p, 34, 92)}"><rect x="262" y="24" width="250" height="74" rx="37" fill="{RED}"/><g class="{bell}"><path d="M300 74q6-6 6-22 0-14 14-14t14 14q0 16 6 22Z" fill="#fff"/><circle cx="320" cy="79" r="5" fill="#fff"/></g>', p.text(354, 72, "Wake up", 34, "B", "#fff"), "</g>")


def lumen(p):
    def pie(x, k, n, col, r=66):
        s = f'<circle cx="{x}" cy="110" r="{r}" fill="#F3EFFF"/>'
        for i in range(n):
            a, b = (-math.pi / 2 + 2 * math.pi * q / n for q in (i, i + 1)); s += f'<path d="M{x} 110L{x + r * math.cos(a):.1f} {110 + r * math.sin(a):.1f}A{r} {r} 0 0 1 {x + r * math.cos(b):.1f} {110 + r * math.sin(b):.1f}Z" fill="{(col[i] if i < k else "none")}" stroke="#2A1A5C" stroke-width="4"/>'
        return s
    A, B = "#F0716A", YEL
    p.add(f'<g class="{on(p, -1.5, 34, 9)}">', pie(120, 1, 2, [A]), pie(330, 1, 3, [B]), p.text(120, 228, "1/2", 50, "B", "#fff", "middle"), p.text(330, 228, "1/3", 50, "B", "#fff", "middle"), "</g>")
    p.add(f'<g class="{on(p, 34, 97, 9)}">', pie(120, 3, 6, [A] * 3), pie(330, 2, 6, [B] * 2), p.text(120, 224, "3/6", 46, "B", "#fff", "middle"), p.text(330, 224, "2/6", 46, "B", "#fff", "middle"), "</g>")
    p.add(p.text(225, 130, "+", 60, "B", "#fff", "middle"), p.text(440, 130, "=", 60, "B", "#fff", "middle"), f'<g class="{on(p, 34, 60, 9)}">', p.text(560, 134, "?", 90, "R", "#fff", "middle"), "</g>", f'<g class="{on(p, 62, 97, 9)}">', pie(560, 5, 6, [A] * 3 + [B] * 2, 76), p.text(560, 236, "5/6", 50, "B", YEL, "middle"), "</g>")


def cased(p):
    cl = p.anim("0%,84%,92%,100%{transform:rotate(0)}88%{transform:rotate(-24deg)}", 4, origin="0% 100%")
    p.add(f'<rect x="40" y="96" width="196" height="136" rx="10" fill="#14132B"/><g class="{cl}"><rect x="40" y="58" width="196" height="34" rx="5" fill="#fff"/><path d="M60 92l22-34h28L88 92ZM118 92l22-34h28l-22 34ZM176 92l22-34h28l-22 34Z" fill="#14132B"/></g>', p.text(138, 160, "git push", 36, "V", "#7CF0A8", "middle"), p.text(138, 204, "TRAILER", 34, "B", YEL, "middle"))
    fr = "".join(f'<rect x="{280 + i * 150}" y="44" width="142" height="104" fill="{c}"/>' + "".join(f'<rect x="{296 + i * 150}" y="{62 + j * 20}" width="{[90, 60, 104, 40][(i + j) % 4]}" height="9" rx="4" fill="#fff" opacity=".85"/>' for j in range(4)) for i, c in enumerate(("#8A3B7C", "#1F6F78", "#C5303A", "#2C6BD6")))
    hol = "".join(f'<rect x="{282 + i * 25}" y="{y}" width="14" height="12" rx="3" fill="#F2B233"/>' for i in range(24) for y in (24, 156))
    c2 = p.clip('<rect x="262" y="14" width="420" height="240"/>')
    p.add(f'<g clip-path="{c2}"><g class="{loop(p, "to{transform:translateX(-600px)}", dur=9)}"><rect x="272" y="16" width="1300" height="160" fill="#0B0A18"/>{fr}{hol}<g transform="translate(600)">{fr}{hol}</g></g></g>')
    p.add("".join(f'<rect x="{284 + i * 18}" y="190" width="11" height="54" rx="5" fill="#FFF4DC" class="{loop(p, "50%{transform:scaleY(.2)}", dur=[.5, .7, .9, .6][i % 4], how="ease-in-out infinite", delay=-(i % 5) * .13, origin="50% 100%")}"/>' for i in range(21)))


def poshan(p):
    p.add(f'<rect y="204" width="680" height="58" fill="{RED}" opacity=".85"/>', p.text(28, 244, "too late", 32, "B", "#fff"), '<path d="M0 204H680" stroke="#fff" stroke-width="3" stroke-dasharray="12 9"/>')
    a = "M20 70C140 60 220 90 330 140"; dr = p.anim("0%{stroke-dashoffset:340}30%,100%{stroke-dashoffset:0}", 9); gd = p.anim("0%,46%{stroke-dashoffset:360}78%,100%{stroke-dashoffset:0}", 9); bad = on(p, 32, 48, 9)
    p.add(f'<path d="{a}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-dasharray="340" class="{dr}"/><path d="M330 140C410 178 470 210 560 250" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="6 14" stroke-linecap="round" class="{bad}"/><path d="M330 140C420 176 520 110 640 60" fill="none" stroke="{YEL}" stroke-width="10" stroke-linecap="round" stroke-dasharray="360" class="{gd}"/>')
    p.add(f'<g transform="translate(330 140)"><g class="{pop(p, 30, 95, 9)}"><circle r="17" fill="{YEL}" stroke="#fff" stroke-width="5"/></g></g><g class="{pop(p, 34, 95, 9)}"><path d="M250 26H430Q444 26 444 40V74Q444 88 430 88H350L334 112 322 88H250Q236 88 236 74V40Q236 26 250 26Z" fill="#fff"/>', p.text(340, 69, "act here", 36, "B", "#0C5A45", "middle"), "</g>", face(620, 140, .9))


def tripwire(p):
    r = p.r; calm = "M0 150" + "".join(f"L{i * 14} {150 + math.sin(i * .8) * 9 + r.uniform(-4, 4):.0f}" for i in range(1, 26)); y = 150; wild = "M350 150"
    for i in range(1, 25):
        y = max(34, min(236, y + r.uniform(-74, 74))); wild += f"L{350 + i * 14} {y:.0f}"
    p.add('<g stroke="#fff" stroke-opacity=".12" stroke-width="2">' + "".join(f'<path d="M0 {q}H680"/>' for q in range(40, 262, 44)) + "</g>")
    p.add(f'<path d="{calm}" fill="none" stroke="#7CF0A8" stroke-width="6" stroke-linejoin="round" stroke-dasharray="460" class="{p.anim("0%{stroke-dashoffset:460}36%,100%{stroke-dashoffset:0}", 8)}"/><path d="{wild}" fill="none" stroke="#FF7A5C" stroke-width="6" stroke-linejoin="round" stroke-dasharray="1700" class="{p.anim("0%,38%{stroke-dashoffset:1700}90%,100%{stroke-dashoffset:0}", 8)}"/><path d="M350 20V250" stroke="{YEL}" stroke-width="5" stroke-dasharray="9 8"/><circle cx="350" cy="20" r="10" fill="{YEL}"/><g transform="translate(180 62)"><g class="{pop(p, 46, 95)}"><rect x="-148" y="-34" width="296" height="66" rx="12" fill="{YEL}"/>', p.text(0, 11, "I’m not sure now", 36, "B", INK, "middle"), "</g></g>")


def aether(p):
    for i, (x, col) in enumerate(((34, "#5AD1C8"), (250, "#FF9F6B"), (466, "#B79CFF"))):
        p.add(f'<rect x="{x}" y="34" width="180" height="140" rx="12" fill="#0E1230"/><rect x="{x + 8}" y="42" width="164" height="124" rx="7" fill="#F4F2FF"/><rect x="{x + 8}" y="42" width="164" height="24" rx="7" fill="{col}"/><path d="M{x + 90} 174v24M{x + 56} 200h68" stroke="#0E1230" stroke-width="10" stroke-linecap="round"/>')
        p.add("".join(f'<rect x="{x + 20 + a * 48}" y="{76 + b * 30}" width="42" height="24" rx="4" fill="#DAD6F0"/>' for a in range(3) for b in range(3)), f'<rect x="{x + 68}" y="106" width="42" height="24" rx="4" fill="{RED}" class="{on(p, 20 + i * 4, 94)}"/>')
        q = p.anim("0%,20%{stroke-dashoffset:120}30%,100%{stroke-dashoffset:0}", 8)
        if i < 2:
            p.add(f'<path d="M{x + 180} 104h36" stroke="{YEL}" stroke-width="6" stroke-dasharray="120" class="{q}"/>')
    cu = p.anim("0%{transform:translate(-90px,40px)}18%,40%{transform:translate(0,0)}100%{transform:translate(-90px,40px)}", 8, "ease-in-out infinite")
    p.add(f'<path d="M124 118v40l10-9 8 17 9-4-8-17h14Z" fill="#14132B" stroke="#fff" stroke-width="3" class="{cu}"/>', p.text(340, 244, "Microscope booked. Everyone knows.", 34, "B", "#fff", "middle"))


GH, IO = "https://github.com/akshatinnovate-png/", "https://akshatinnovate-png.github.io/"
COACHES = [
    ("sutradhar", "Sutradhar", "#4B2A86", "#24124A", sutradhar, "When an AI agent asks a bank to pay, who checks it? Sutradhar asks who is acting, whether they were allowed, and whether it’s what the customer meant.", "3rd, Perfios final, IIT Bombay Techfest 2026", None, GH + "Sutradhar-BFSI"),
    ("kinshield", "KinShield", "#8A1A30", "#3C0A16", kinshield, "Fooling one frightened person is easy. KinShield ties a family’s phones and their bank into one shield.", "Built with Saharsh Kumar and Aarush", IO + "KinShield/", GH + "KinShield"),
    ("mercury", "Mercury", "#27303F", "#12161F", mercury, "A sign language interpreter that watches your hands through a webcam, builds the sentence and says it out loud.", "Global 1st in Coding, Design Championship 2026", None, GH + "Mercury"),
    ("reachgrid", "ReachGrid India", "#B8650B", "#CFE3A8", reachgrid, "Finds where EV charging is out of reach, says how sure it is, and tests which new sites help the most people per rupee.", "By team GoingAgain", IO + "EV-Infra-ReachGrid-India/", GH + "EV-Infra-ReachGrid-India"),
    ("saathi", "Saathi", "#0C5A45", "#062E23", saathi, "A companion for elders with memory loss and the families who love them. Aaji talks in Marathi, Riya reads it in English.", "", None, GH + "Saathi-Alexa"),
    ("caregraph", "CAREGRAPH", "#1B3F94", "#0C1F50", caregraph, "Give it a pile of medical records. It shows what changed, what conflicts and what’s missing, with the evidence behind every line.", "", IO + "CareGraph/", GH + "CareGraph"),
    ("aegisedge", "AegisEdge", "#B8391A", "#4A150A", aegis, "Memory for devices that lose signal. Pull the plug, start it again, and everything it knew is still there.", "", "https://aegisedge.netlify.app/", GH + "AegisEdge"),
    ("aquasentinel", "AquaSentinel", "#0F5F8C", "#0A2238", aqua, "Floods, leaks, empty tanks and hot days, on one screen. It warns the caretaker early enough to do something about it.", "", IO + "AquaSentiel/", GH + "AquaSentiel"),
    ("lumen", "LUMEN OS", "#5A2E9E", "#2A1A5C", lumen, "Two students can get the same sum wrong for different reasons. LUMEN finds the reason, then shows the idea in a way that student can use.", "", IO + "DyslexGone.edu/", GH + "DyslexGone.edu"),
    ("cased", "cased2.0", "#8E2A63", "#3E0E2A", cased, "Point it at your code and it makes a launch film: real source on screen, original music, and every cut on the beat.", "", IO + "CaseD/", GH + "CaseD"),
    ("poshansetu", "PoshanSetu", "#2C6E3A", "#14401E", poshan, "Don’t wait for a child to cross a line. Watch which way they’re heading and act while recovery is still simple.", "By Team 7", None, GH + "PoshamSetu"),
    ("tripwire", "TRIPWIRE-LOB", "#2B2F5E", "#10122E", tripwire, "Market models rarely crash. They keep being confident and wrong. This one notices the market has changed, and says so.", "Built with Saharsh Kumar", None, GH + "Twipwire-lob"),
    ("aether", "Aether", "#1D6A74", "#0C343A", aether, "Projects, papers, equipment, calendar and chat in one place for a whole lab. Change something once and everyone sees it.", "", None, GH + "Aether-Intelligence"),
]


def coach(i):
    key, name, col, dark, win, desc, note, _, _ = COACHES[i]
    H = 776
    p = Pic(H, f"Coach {i + 1}: {name}. {desc} {note}".strip(), 40 + i)
    k = i / len(COACHES) * .3
    p.sky(k, H); p.stars(46, 70)
    p.add(p.hills(60, 26, lerp_hex("#171A48", "#3A2A72", k * 3), 40, i + 3, 120))
    p.add('<path d="M0 14Q200 34 400 14T800 14" fill="none" stroke="#6A68A8" stroke-width="2.500"/>')
    bob = p.anim("25%{transform:translateY(-1.500px)}50%{transform:translateY(0)}75%{transform:translateY(-1px)}", .62, fast=True)
    p.add(f'<rect y="704" width="800" height="72" fill="#0A0A1E"/><g class="{bob}"><path d="M0 74Q0 48 40 48H760Q800 48 800 74V96H0Z" fill="{lerp_hex(col, "#000000", .35)}"/>' + "".join(f'<rect x="{x}" y="38" width="66" height="14" rx="5" fill="{lerp_hex(col, "#000000", .5)}"/>' for x in (110, 366, 622)) + f'<rect y="84" width="800" height="588" fill="{p.grad((0, lerp_hex(col, "#FFFFFF", .08)), (1, lerp_hex(col, "#000000", .18)))}"/><rect y="84" width="800" height="7" fill="#fff" opacity=".22"/>')
    p.add(f'<circle cx="400" cy="250" r="470" fill="{p.glow("#FFE6A8", .22)}"/>' if False else "", f'<rect x="46" y="108" width="708" height="290" rx="26" fill="{lerp_hex(col, "#000000", .55)}"/><rect x="52" y="114" width="696" height="278" rx="22" fill="#D9CDB8"/>')
    cp = p.clip(f'<rect width="{W0}" height="{H0}" rx="16"/>')
    p.add(f'<g transform="translate(60 122)"><g clip-path="{cp}"><rect width="{W0}" height="{H0}" fill="{dark}"/>'); win(p); p.add('<path d="M470 0L330 262H380L520 0ZM548 0L408 262H424L564 0Z" fill="#fff" opacity=".07"/></g></g>')
    size = p.fit(name, 74, 560); p.add(p.text(54, 470, name, size, "R", CREAM), f'<rect x="672" y="418" width="80" height="60" rx="8" fill="{CREAM}"/>', p.text(712, 463, f"C{i + 1}", 42, "B", lerp_hex(col, "#000000", .3), "middle"))
    y = p.para(54, 516, desc, 31, 696, fill="#FFF9EC", lead=1.24)
    if note:
        p.add(p.text(54, y + 6, note, 30, "B", YEL))
    p.add(f'<rect y="664" width="800" height="12" fill="{YEL}"/><rect y="676" width="800" height="16" fill="#1A182E"/></g>')
    p.add(*(p.wheel(x, 708, 27, 1.0) for x in (112, 188, 612, 688)), '<path d="M80 708H220M580 708H720" stroke="#4A4670" stroke-width="9" stroke-linecap="round"/>')
    p.rails(737); return p


GOODS = [
    ("gridsphere", "GridSphere", "#F2B233", "A concept for an AI-run microgrid, where homes trade power and the grid spots faults early.", "Top 5, NIT Jamshedpur. Incubated at CIIC"),
    ("carbonroute", "CarbonRoute", "#4FBF7A", "Plans delivery routes for a whole fleet, weighing time, cost, emissions, distance and reliability together.", "Built for RevenueCat Shipathon"),
    ("fraud", "Fraud Detection", "#F0716A", "Catches people who cheat on product returns, by looking for suspicious patterns in every return.", "1st, Junior Category, Amazon AWS Innovate X"),
    ("kinexa", "Kinexa", "#6FB7F2", "A communication bridge for deaf athletes, so they can follow the game and be understood.", "Top 40, Samsung Solve for Tomorrow India 2026"),
    ("trading", "Trading platform", "#B79CFF", "A trading intelligence platform for Indian traders.", "National Finalist, Economic Times AI Hackathon 2026"),
    ("waste", "Waste Sorter", "#8FD16A", "Software that sorts waste into the right categories, shown as an AR/VR model.", "National runner-up, Design Championship 2025 (ICT 360)"),
    ("cyber", "Cyberbullying Detection", "#FF9F6B", "A concept that looks for harmful messages online and warns early, before things get worse.", "National runner-up, SparkX, IIT Bombay Techfest 2025"),
    ("blix", "Blix Bot", "#FFCB1F", "A small mobile robot that plays football. It was the first win.", "Runner-up, Best Innovation, Blixathon 2024"),
]


def cargo(p, k, c):
    """Drawn in a 190 by 170 space."""
    if k == "gridsphere":
        d = p.anim("to{stroke-dashoffset:-44}", 1.2)
        return "".join(f'<path d="M{x} {y}v-34l24-20 24 20v34Z" fill="{q}"/><rect x="{x + 16}" y="{y - 26}" width="16" height="15" fill="#FFF4DC"/>' for x, y, q in ((4, 70, c), (134, 70, "#F0716A"), (70, 164, "#6FB7F2"))) + f'<path d="M54 52H132M34 74L84 116M156 74L112 116" stroke="{YEL}" stroke-width="6" stroke-dasharray="8 14" stroke-linecap="round" class="{d}"/>'
    if k == "carbonroute":
        return f'<path id="cr" d="M10 150C10 80 80 130 90 80S170 80 176 22" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M10 150C70 170 150 150 176 22" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-dasharray="7 10"/><circle cx="10" cy="150" r="11" fill="#fff"/><circle cx="176" cy="22" r="11" fill="{RED}"/><g><rect x="-22" y="-22" width="28" height="20" rx="3" fill="#fff"/><path d="M8-16h9l7 8v6H8Z" fill="{YEL}"/><circle cx="-12" r="5" fill="#14132B"/><circle cx="14" r="5" fill="#14132B"/><animateMotion dur="5s" repeatCount="indefinite" path="M10 150C10 80 80 130 90 80S170 80 176 22"/></g>'
    if k == "fraud":
        s = p.anim("0%{transform:translateY(0)}50%{transform:translateY(118px)}100%{transform:translateY(0)}", 3.4, "ease-in-out infinite")
        return f'<rect x="20" y="40" width="150" height="124" rx="6" fill="#D9A15F"/><path d="M20 76H170M82 40h26v50l-13-9-13 9Z" fill="#B97F3E" stroke="#B97F3E" stroke-width="3"/><g transform="translate(140 132)"><circle r="25" fill="{RED}"/>{CROSS}</g><rect x="6" y="38" width="178" height="8" rx="4" fill="#7CF0A8" class="{s}"/>'
    if k == "kinexa":
        r = p.anim("50%{transform:rotate(-20deg)}", .8, "ease-in-out infinite", origin="50% 100%", fast=True)
        return f'<circle cx="86" cy="34" r="20" fill="#D99A6C"/><path d="M86 56L74 104M74 104L108 128 98 164M74 104L46 132 20 122" stroke="{c}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M84 66L124 78 146 52" stroke="{c}" stroke-width="13" stroke-linecap="round" fill="none"/><g class="{r}" stroke="#D99A6C" stroke-width="8" stroke-linecap="round"><path d="M146 50l-12-22M148 48v-30M151 50l12-22"/></g>'
    if k == "trading":
        return "".join(f'<g class="{p.anim("50%{transform:translateY(" + str((-1) ** i * 13) + "px)}", 1.6 + i * .3, "ease-in-out infinite")}"><path d="M{20 + i * 36} {y - 22}V{y + h + 20}" stroke="#fff" stroke-width="4"/><rect x="{8 + i * 36}" y="{y}" width="24" height="{h}" rx="3" fill="{q}"/></g>' for i, (y, h, q) in enumerate(((98, 40, RED), (72, 50, "#4FBF7A"), (80, 30, RED), (46, 56, "#4FBF7A"), (30, 48, "#4FBF7A"))))
    if k == "waste":
        o = "".join(f'<path d="M{x} 104h50l-6 60h-38Z" fill="{q}"/><rect x="{x - 4}" y="96" width="58" height="11" rx="4" fill="{q}"/>' for x, q in ((4, "#4FBF7A"), (70, "#2C6BD6"), (136, YEL)))
        for i, (x, sh) in enumerate(((29, '<path d="M-14 0q0-16 14-16t14 16q-14 12-28 0Z" fill="#8FD16A"/>'), (95, '<rect x="-9" y="-18" width="18" height="34" rx="6" fill="#CFE9FF"/>'), (161, '<rect x="-14" y="-12" width="28" height="22" fill="#D9A15F"/>'))):
            o += f'<g transform="translate({x} 24)"><g class="{p.anim("0%{transform:translateY(-34px);opacity:0}15%{opacity:1}70%{transform:translateY(76px) rotate(200deg);opacity:1}76%,100%{transform:translateY(90px) rotate(200deg);opacity:0}", 3, "ease-in infinite", -i)}">{sh}</g></g>'
        return o
    if k == "cyber":
        return f'<path d="M10 20H130Q142 20 142 32V72Q142 84 130 84H50L24 106 30 84H10Q-2 84-2 72V32Q-2 20 10 20Z" fill="#5A5880"/>' + p.text(70, 66, "@#$!", 42, "B", "#FFD0CC", "middle") + f'<g transform="translate(132 114)"><g class="{p.anim("50%{transform:scale(1.12)}", 1.4, "ease-in-out infinite", origin="50% 50%")}"><path d="M0-46L50 40H-50Z" fill="{c}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="M0-16v28M0 24v3" stroke="#14132B" stroke-width="9" stroke-linecap="round"/></g></g>'
    b = p.anim("0%,100%{transform:translateX(0)}50%{transform:translateX(34px)}", 1.6, "ease-in-out infinite")
    return f'<g class="{p.anim("50%{transform:translateX(9px)}", 1.6, "ease-in-out infinite")}"><rect x="14" y="70" width="96" height="66" rx="16" fill="{c}"/><rect x="28" y="36" width="68" height="44" rx="14" fill="#E9ECF8"/><circle cx="48" cy="58" r="7" fill="#14132B"/><circle cx="76" cy="58" r="7" fill="#14132B"/><path d="M62 36V16" stroke="#E9ECF8" stroke-width="5"/><circle cx="62" cy="13" r="7" fill="{RED}"/>{p.wheel(36, 142, 21, .8)}{p.wheel(90, 142, 21, .8)}</g><g class="{b}"><circle cx="146" cy="146" r="18" fill="#fff"/><path d="M146 137l9 6-3 10h-12l-3-10Z" fill="#14132B"/></g>'


def goods(i):
    key, name, col, desc, note = GOODS[i]
    p = Pic(420, f"Goods wagon: {name}. {desc} {note}.", 70 + i)
    p.sky(.3 + i * .012, 420); p.stars(26, 90); p.add(p.hills(120, 34, "#2A2563", 34, i + 11, 300))
    p.add('<rect y="366" width="800" height="54" fill="#0A0A1E"/>')
    p.add(f'<rect x="14" y="18" width="772" height="310" rx="10" fill="#1D1A3C"/><path d="M14 40H786M14 306H786" stroke="{col}" stroke-width="6"/><rect x="34" y="56" width="214" height="234" rx="8" fill="{lerp_hex(col, "#14132B", .72)}"/><g transform="translate(46 88)">', cargo(p, key, col), "</g>")
    p.add(p.text(272, 96, name, p.fit(name, 50, 490), "R", col)); y = p.para(272, 138, desc, 29, 496, fill="#FFF9EC", lead=1.2); p.para(272, y + 8, note, 28, 496, "B", YEL, 1.12)
    p.add('<rect x="0" y="328" width="800" height="14" fill="#4A4670"/>', *(p.wheel(x, 354, 22, .9) for x in (110, 172, 628, 690))); p.rails(377); return p
