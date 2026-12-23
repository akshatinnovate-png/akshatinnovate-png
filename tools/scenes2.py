"""Portrait, coaches, gauges, lab, chart, crew, route, papers, asteroids, luggage, sunrise."""
import functools, math
from PIL import Image, ImageDraw, ImageOps
from lib import *
from coaches import COACHES, GOODS, coach, goods, TICK


FLICK = "50%{opacity:.15}"


def portrait():
    p = Pic(1060, "A portrait of Akshat Sarkar made entirely out of city lights, seen from the train at night.", 21, "#05061A")
    p.add(f'<rect width="800" height="1060" fill="{p.grad((0, "#0E3038"), (.05, "#070A22"), (.75, "#05061A"), (1, "#070B22"))}"/>')
    im = Image.open(HERE / "photo.jpg").convert("RGB"); g = ImageOps.grayscale(im)
    m = Image.new("L", (im.width + 2, im.height + 2), 255); m.paste(g, (1, 1)); m = m.point(lambda v: 255 if v > 226 else v)
    ImageDraw.floodfill(m, (0, 0), 0, thresh=14); back = m.crop((1, 1, im.width + 1, im.height + 1))
    from PIL import ImageFilter
    back = back.point(lambda v: 255 if v else 0).filter(ImageFilter.MinFilter(9))
    # lift the hair and shirt, sharpen the eyes, so small lights can still carry them
    lit = ImageOps.autocontrast(g.filter(ImageFilter.UnsharpMask(9, 90, 0)).filter(ImageFilter.GaussianBlur(1.2)), cutoff=1)
    step, tone, spark = 6, [{}, {}, {}], []
    for j, y in enumerate(range(56, 872, step)):
        last = {}
        for x in range(6 + (j % 2) * step // 2, 798, step):
            px, py = int((.09 + x / 800 * .82) * 800), min(799, int((.085 + (y - 56) / 816 * .836) * 800))
            if back.getpixel((px, py)) == 0:
                continue
            q = lit.getpixel((px, py)) / 255; dark = g.getpixel((px, py)) < 98
            r = round(max(.5, (q ** 1.5) * 3.5) * 2.5) / 2.5
            t = 2 if dark and q < .62 else 0 if q > .6 else 1
            if t == 2:
                r = round((.75 + q * 2.6) * 2.5) / 2.5
            tone[t].setdefault((r, p.r.randrange(4)), []).append(f"M{x} {y}h0")
            if t == 2 and y < 270 and p.r.random() < .06:
                spark.append(f"M{x} {y}h0")
    ins = [p.enter("opacity:0", 1.1, .3 + i * .5, "ease-out") for i in range(4)]
    p.add(f'<ellipse cx="400" cy="420" rx="400" ry="420" fill="{p.glow("#FF9A3C", .32)}"/>')
    for t, col in zip(tone, ("#FFE7AE", "#FFB347", "#5D6BD8")):
        for (r, w), d in sorted(t.items()):
            p.add(f'<g class="{ins[w]}"><path d="{"".join(d)}" stroke="{col}" stroke-width="{r * 2:.1f}" stroke-linecap="round"/></g>')
    for i in range(3):  # a few lights flicker, the rest stay still
        p.add(f'<path d="{"".join(spark[i::3])}" stroke="#FFF1CC" stroke-width="5" stroke-linecap="round" class="{p.anim(FLICK, 2.6 + i, "ease-in-out infinite", -i)}"/>')
    # rooftops under the lights, so the face belongs to the city
    x = 0; o = []
    while x < 800:
        w, h = p.r.randint(34, 80), p.r.randint(6, 34); o.append(f'<rect x="{x}" y="{886 - h}" width="{w}" height="{h + 170}"/>'); x += w
    p.add(f'<g fill="#04040F">{"".join(o)}</g><rect y="884" width="800" height="176" fill="{p.grad((0, "#04040F"), (1, "#070B22"))}"/>')
    p.add(p.text(400, 950, "Every light, one at a time.", 60, "R", CREAM, "middle")); p.para(400, 1000, "He works on AI, robotics and edge systems.", 32, 740, fill="#C9C6E6", anchor="middle")
    return p


def boarding():
    p = Pic(300, "Now boarding: thirteen coaches, one project in each. Tap a coach to go inside.", 22)
    p.sky(0, 300); p.stars(60, 260); p.add(p.text(400, 122, "Now boarding", 98, "R", YEL, "middle")); p.para(400, 180, "Thirteen coaches with a project in each. Tap a coach to go inside.", 34, 620, anchor="middle")
    return p


def plate(label, w, side):
    p = Pic(96, label, 1, "#0A0A1E", w); x0, x1 = (24 if side != "r" else 10), (w - 24 if side != "l" else w - 10)
    a = p.anim("50%{transform:translateX(8px)}", 1.3, "ease-in-out infinite"); m = (x0 + x1) / 2
    p.add(f'<rect x="{x0}" y="10" width="{x1 - x0}" height="68" rx="10" fill="{YEL if side != "r" else CREAM}"/><rect x="{x0 + 6}" y="16" width="{x1 - x0 - 12}" height="56" rx="6" fill="none" stroke="{INK}" stroke-width="3"/>', p.text(m - 18, 58, label, 42, "B", INK, "middle"))
    e = m - 18 + p.width(label, 42, "B") / 2 + 18
    p.add(f'<path d="M{e:.0f} 44h30m-12-12l12 12-12 12" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round" class="{a}"/>'); return p


LANG = [("Python", 21.9, "#FFCB1F"), ("Swift", 20.0, "#FF7A4A"), ("TypeScript", 17.4, "#5AA9FF"), ("C++", 11.7, "#B79CFF"), ("Rust", 9.5, "#E98A5B"), ("JavaScript", 8.2, "#FFE36B"), ("ONNX", 6.0, "#7CE0D0"), ("Ruby", 5.3, "#FF6B7C")]


def engine():
    p = Pic(1390, "The engine room. Languages: " + ", ".join(f"{n} {v}%" for n, v, _ in LANG) + ". What drives it: systems thinking, optimisation, resource efficiency, sustainability, risk and reliability, automation and industrial inspection.", 23, "#1A1420")
    p.add(f'<rect width="800" height="1390" fill="{p.grad((0, "#0A0A1E"), (.05, "#2B1E26"), (.7, "#3A2220"), (1, "#1A0E12"))}"/><g fill="#4A3530">' + "".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x in (22, 778) for y in range(60, 1330, 62)) + "</g>")
    p.add(p.text(400, 122, "The engine room", 78, "R", CREAM, "middle"), p.text(400, 168, "What it runs on", 34, "A", "#FFD9B0", "middle"))
    p.add('<path d="M400 210V990M210 290H590M210 498H590M210 706H590M210 914H590" stroke="#8A5A34" stroke-width="18" fill="none"/>')
    for i, (n, v, c) in enumerate(LANG):
        x, y = (210, 590)[i % 2], 290 + (i // 2) * 208; sh = p.anim("50%{transform:rotate(3deg)}", 1.1 + i * .13, "ease-in-out infinite", fast=True); ang = -120 + v / 25 * 240; go = p.enter(f"transform:rotate({-120 - ang:.0f}deg)", 1.6, .3 + i * .12, "cubic-bezier(.3,1.7,.5,1)")
        L = 2 * math.pi * 66; arc = L * 240 / 360
        p.add(f'<g transform="translate({x} {y})"><circle r="88" fill="#C88A4A"/><circle r="80" fill="#17121C"/><circle r="66" fill="none" stroke="#3C3240" stroke-width="11" stroke-dasharray="{arc:.0f} {L:.0f}" transform="rotate(150)"/><circle r="66" fill="none" stroke="{c}" stroke-width="11" stroke-dasharray="{arc * v / 25:.0f} {L:.0f}" transform="rotate(150)"/><g transform="rotate({ang:.1f})"><g class="{go}"><g class="{sh}"><path d="M-4 8L0-54L4 8Z" fill="#fff"/></g></g></g><circle r="10" fill="{c}"/>', p.text(0, 44, f"{v}%", 32, "B", "#fff", "middle"), "</g>")
        w = p.width(n, 32, "B") + 28; p.add(f'<rect x="{x - w / 2:.0f}" y="{y + 60}" width="{w:.0f}" height="42" rx="6" fill="{c}"/>', p.text(x, y + 92, n, 32, "B", INK, "middle"))
    # the fire
    p.add(f'<ellipse cx="400" cy="1230" rx="440" ry="220" fill="{p.glow("#FF7A2E", .8)}" class="{p.anim("50%{opacity:.6}", 1.9, "ease-in-out infinite")}"/><path d="M60 1390V1140Q60 1070 130 1070H670Q740 1070 740 1140V1390Z" fill="#120B10" stroke="#8A5A34" stroke-width="12"/>')
    for i in range(15):
        x = 92 + i * 44; h = p.r.randint(60, 130); c = p.anim("0%,100%{transform:scaleY(1)}30%{transform:scaleY(.6)}65%{transform:scaleY(1.2)}", p.r.uniform(.7, 1.4), "ease-in-out infinite", -p.r.random(), origin="50% 100%")
        p.add(f'<path d="M{x - 34} 1390Q{x - 34} {1390 - h * .6:.0f} {x} {1390 - h}Q{x + 34} {1390 - h * .6:.0f} {x + 34} 1390Z" fill="{["#FF5A2E", "#FF8A2E", "#FFC23C"][i % 3]}" opacity=".85" class="{c}"/>')
    p.para(400, 1126, "Fuel: systems thinking, optimisation, resource efficiency, sustainability, risk and reliability, automation.", 32, 580, "B", "#FFF4DC", 1.25, "middle")
    return p


def lab():
    p = Pic(1010, "May to June 2026, IIT Kharagpur. He was invited by Professor S. K. Pal to the Centre of Excellence in Advanced Manufacturing Technology as an external collaborator and AI researcher. He built a deep-learning vision model that finds and checks the tiny parts on a circuit board.", 24, "#0B2A22")
    p.add(f'<rect width="800" height="1010" fill="{p.grad((0, "#1A0E12"), (.05, "#0D3A2E"), (1, "#07201A"))}"/>', p.text(400, 118, "IIT Kharagpur", 82, "R", CREAM, "middle"), p.text(400, 166, "May to June 2026", 36, "B", YEL, "middle"))
    p.add('<rect x="50" y="200" width="700" height="430" rx="14" fill="#146B4A"/><rect x="50" y="200" width="700" height="430" rx="14" fill="none" stroke="#0A4430" stroke-width="7"/><g fill="none" stroke="#2FA377" stroke-width="5">' + "".join(f'<path d="{d}"/>' for d in ("M70 260H180L230 310V420", "M70 300H160L200 340V560H330", "M730 250H600L560 290V360", "M730 590H640L590 540V470", "M330 610V560L380 510V470", "M440 215V270L470 300", "M730 420H640", "M70 590H150L180 560")) + "</g>")
    parts = [(120, 370, 60, 34, "#14132B", "R12"), (350, 300, 190, 150, "#14132B", "chip"), (590, 360, 74, 44, "#D9C27A", "C4"), (140, 480, 48, 70, "#14132B", "Q1"), (420, 520, 86, 40, "#C9CCDA", "X1"), (620, 500, 70, 34, "#14132B", "R7"), (250, 236, 64, 34, "#D9C27A", "C9")]
    for i, (x, y, w, h, c, n) in enumerate(parts):
        if n == "chip":
            p.add('<g fill="#C9CCDA">' + "".join(f'<rect x="{x + 14 + q * 24}" y="{y - 11}" width="10" height="{h + 22}"/>' for q in range(7)) + "</g>")
        p.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/><rect x="{x}" y="{y}" width="{w}" height="6" fill="#fff" opacity=".18"/>')
        L = 2 * (w + h) + 90; a = 6 + (x - 50) / 700 * 40
        c1 = p.anim(f"0%,{a:.0f}%{{stroke-dashoffset:{L}}}{a + 9:.0f}%,94%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:{L}}}", 9)
        p.add(f'<rect x="{x - 12}" y="{y - 14}" width="{w + 24}" height="{h + 28}" fill="none" stroke="{YEL}" stroke-width="5" stroke-dasharray="{L}" class="{c1}"/>')
    p.add(p.text(445, 384, "found", 44, "V", "#7CF0A8", "middle"))
    be = p.anim("0%{transform:translateX(0)}46%{transform:translateX(690px)}50%,100%{transform:translateX(690px);opacity:0}", 9)
    p.add(f'<g class="{be}"><rect x="-60" y="200" width="112" height="430" fill="{p.grad((0, "#7CF0A8", 0), (1, "#7CF0A8", .55), x2=1, y2=0)}"/><rect x="50" y="200" width="5" height="430" fill="#D6FFE6"/></g>')
    y = p.para(60, 694, "Invited by Prof. S. K. Pal to the Centre of Excellence in Advanced Manufacturing Technology, as an external collaborator and AI researcher.", 33, 690)
    p.para(60, y + 14, "He built a deep-learning vision model that finds the tiny parts on a circuit board, checks each one, and spots broken traces.", 33, 690, fill="#BFF0D8"); return p


CHART = [("2026", [
    ("US$9,500 grant", "Emergent Ventures, Mercatus Center at George Mason University", "TS-GLDC"),
    ("Global 1st, Coding", "International Design Championship 2026. Also topped the North & East region", "Mercury"),
    ("3rd place", "Perfios Agentic AI in BFSI Hackathon, IIT Bombay Techfest. ₹30,000 prize and an internship offer", "Sutradhar"),
    ("1st, Junior Category", "Amazon AWS Innovate X, from over 60,000 entries", "Fraud Detection"),
    ("INSPIRE MANAK", "2025 National Awardee, DST and NIF India, with a ₹10,000 development grant", "TS-GLDC"),
    ("5th rank", "Rhapsody 4.0, IISc Bengaluru. Only school student in the ranking", "Open field"),
    ("National Finalist", "Economic Times AI Hackathon", "Trading platform"),
    ("Top 40", "Samsung Solve for Tomorrow India, FITT, IIT Delhi", "Kinexa"),
    ("₹5 lakh seed", "Incubated at CIIC, NIT Jamshedpur (DST–NIDHI)", "GridSphere"),
    ("Campus Ambassador", "IIT Bombay Techfest, among the top 300", "Techfest"),
    ("B rating, 89/100", "M8ven Trust Index, independent trust scoring", "Trust score")]),
    ("2025", [
    ("National Runner-up", "International Design Championship (ICT 360), Middle Coding", "Waste Sorter"),
    ("National Runner-up", "SparkX, IIT Bombay Techfest", "Cyberbullying Detection"),
    ("Top 5, Honorary Awardee", "Industry Academia Conclave, ITBI, NIT Jamshedpur. Trophy and cash prize", "GridSphere")]),
    ("2024", [("Runner-up", "Best Innovation Category, Blixathon, IIT Bombay Techfest", "Blix Bot")])]


def chart():
    m = Pic(10, "x"); hs = 0
    for _, rows in CHART:
        hs += 84 + sum(98 + len(m.wrap(b, 28, 560)) * 33 for _, b, _ in rows)
    H = int(hs + 280); p = Pic(H, "Reservation chart, every result. " + " ".join(f"{y}: " + "; ".join(f"{a}, {b} ({c})" for a, b, c in rows) + "." for y, rows in CHART), 25, "#7A1A24")
    p.add(f'<rect width="800" height="{H}" fill="{p.grad((0, "#07201A"), (.03, "#8A1A24"), (1, "#6A121C"))}"/><g fill="#5A0E18">' + "".join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x in (16, 784) for y in range(70, H, 70)) + "</g>")
    p.add(f'<rect x="42" y="58" width="726" height="{H - 100}" fill="#000" opacity=".3"/><path d="M34 48H766V{H - 58}' + "".join(f"L{766 - (i + 1) * 30.5:.0f} {H - 58 + (10 if i % 2 else -6)}" for i in range(24)) + f'Z" fill="#FFF7E4"/><rect x="330" y="30" width="140" height="38" fill="{YEL}" opacity=".9"/>')
    p.add(p.text(400, 132, "Reservation chart", 68, "R", INK, "middle"), p.text(400, 176, "Every seat on this train was earned", 33, "A", "#6A5A4A", "middle")); y = 204; k = 0
    for yr, rows in CHART:
        p.add(f'<rect x="58" y="{y}" width="684" height="54" fill="{INK}"/>', p.text(76, y + 42, yr, 46, "B", YEL)); y += 84
        for a, b, c in rows:
            ls = p.wrap(b, 28, 560); h = 98 + len(ls) * 33; k += 1
            p.add(p.text(68, y + 26, f"{k:02d}", 44, "V", RED), p.text(130, y + 24, a, 38, "B", INK)); t = p.text(130, y + 58, c, 29, "B", "#1D54B4")
            p.add(t, *(p.text(130, y + 91 + i * 33, l, 28, "A", "#4A4038") for i, l in enumerate(ls)))
            tk = p.anim("0%{stroke-dashoffset:90}6%,96%{stroke-dashoffset:0}100%{stroke-dashoffset:90}", 14, "ease-out infinite", -14 + .3 * k)
            p.add(f'<path d="M690 {y + 34}l14 18 30-42" fill="none" stroke="#1F9A5A" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="90" class="{tk}"/><path d="M60 {y + h - 20}H740" stroke="#E2D3B4" stroke-width="3"/>'); y += h
    return p


CREW = [("Founder", "GridSphere", "2025 to now", "A smart AI microgrid, incubated at CIIC, NIT Jamshedpur.", "#F2B233"), ("Grantee", "Emergent Ventures", "October 2026 to now", "Developing TS-GLDC, the leak tape.", "#E0303A"), ("Intern", "Akshen Electric", "August 2026 to now", "Market research and product validation for electric two-wheelers.", "#3FA7E0"), ("AI Researcher", "IIT Kharagpur", "May to June 2026", "Machine vision for circuit boards. Finished.", "#2FA377"), ("Team Lead", "IASC, a NASA citizen science programme", "4 to 28 January 2027", "Searching for asteroids. Coming up next.", "#8A5CF0")]


def crew():
    p = Pic(1310, "The jobs he has held. " + " ".join(f"{a}, {b}, {c}. {d}" for a, b, c, d, _ in CREW), 26, "#23203C")
    p.add(f'<rect width="800" height="1310" fill="{p.grad((0, "#5A0E18"), (.05, "#2A2650"), (1, "#141230"))}"/>', p.text(400, 124, "One passenger, five caps", 62, "R", CREAM, "middle"), '<rect x="40" y="166" width="720" height="14" rx="7" fill="#C88A4A"/>')
    for i, (a, b, c, d, col) in enumerate(CREW):
        y = 196 + i * 218; s = p.anim("50%{transform:rotate(4deg)}", 2.4 + i * .3, "ease-in-out infinite", -i * .5, origin="50% 0%")
        p.add(f'<rect x="40" y="{y}" width="720" height="202" rx="16" fill="#1A1838"/><rect x="40" y="{y}" width="12" height="202" rx="6" fill="{col}"/><g class="{s}"><path d="M150 {y - 4}v34" stroke="#C88A4A" stroke-width="6"/><path d="M82 {y + 108}Q74 {y + 34} 150 {y + 30}T218 {y + 108}Z" fill="{col}"/><path d="M82 {y + 92}H218V{y + 118}H82Z" fill="{INK}"/><path d="M74 {y + 118}H226Q206 {y + 150} 150 {y + 150}T74 {y + 118}Z" fill="#0A0A18"/><circle cx="150" cy="{y + 72}" r="15" fill="{YEL}"/><path d="M143 {y + 72}l5 6 10-12" stroke="{INK}" stroke-width="4" fill="none"/></g>')
        p.add(p.text(256, y + 50, a, 46, "R", col if col != "#E0303A" else "#FF8088"), p.text(256, y + 88, b, p.fit(b, 31, 490, "B"), "B", CREAM), p.text(256, y + 122, c, 31, "V", YEL)); p.para(256, y + 156, d, 28, 484, fill="#C9C6E6", lead=1.12)
    return p


STOPS = [("2023", "The school lab opens", "Three wires, one hole."), ("December 2024", "First win", "Blix Bot, IIT Bombay Techfest."), ("October to December 2025", "Three in three months", "Design Championship, NIT Jamshedpur, SparkX."), ("January to March 2026", "It gets steeper", "Amazon, INSPIRE MANAK, IISc Bengaluru."), ("May to June 2026", "IIT Kharagpur", "Teaching a camera to inspect circuit boards."), ("October 2026", "The booster fires", "US$9,500 from Emergent Ventures."), ("November to December 2026", "Orbit", "Mercury comes first. Sutradhar comes third."), ("January 2027", "Next stop: asteroids", "")]


def route():
    p = Pic(1500, "Route map. " + " ".join(f"{a}: {b}. {c}" for a, b, c in STOPS), 27, "#12325A")
    p.add(f'<rect width="800" height="1500" fill="{p.grad((0, "#141230"), (.04, "#123A66"), (1, "#0A1838"))}"/><g stroke="#1E5088" stroke-width="2" opacity=".6">' + "".join(f'<path d="M0 {y}H800"/>' for y in range(60, 1500, 50)) + "".join(f'<path d="M{x} 50V1500"/>' for x in range(25, 800, 50)) + "</g>", p.text(400, 124, "The route so far", 78, "R", CREAM, "middle"))
    ys = [230 + i * 164 for i in range(8)]; xs = [96, 96, 150, 96, 150, 96, 150, 96]
    d = f"M96 {ys[0]}"
    for i in range(1, 8):
        d += f"V{ys[i - 1] + 50}L{xs[i]} {ys[i - 1] + 50 + abs(xs[i] - xs[i - 1])}V{ys[i]}" if xs[i] != xs[i - 1] else f"V{ys[i]}"
    dn = p.anim("to{stroke-dashoffset:-60}", 1.6)
    p.add(f'<path d="{d}V1500" fill="none" stroke="#0A1838" stroke-width="34" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{RED}" stroke-width="22" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-dasharray="8 22" class="{dn}"/><path d="M96 {ys[7]}V1500" stroke="{RED}" stroke-width="22" stroke-dasharray="14 14"/>')
    for i, (a, b, c) in enumerate(STOPS):
        q = p.anim("0%{transform:scale(1);opacity:.8}70%,100%{transform:scale(2.3);opacity:0}", 3, "ease-out infinite", -i * .4, origin="50% 50%"); x, y = xs[i], ys[i]
        p.add(f'<circle cx="{x}" cy="{y}" r="24" fill="none" stroke="{YEL}" stroke-width="5" class="{q}"/><circle cx="{x}" cy="{y}" r="24" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>', p.text(216, y - 24, a, 33, "V", YEL), p.text(216, y + 20, b, 45, "R", CREAM), p.text(216, y + 56, c, p.fit(c, 30, 560, "A") if c else 30, "A", "#BFD6F2"))
    p.add(f'<g><g transform="rotate(90)"><rect x="-42" y="-17" width="84" height="34" rx="12" fill="{YEL}" stroke="{INK}" stroke-width="5"/><path d="M-26-6h14v12h-14zM-4-6h14v12h-14z" fill="{INK}"/><circle cx="32" r="6" fill="#fff"/></g><animateMotion dur="16s" repeatCount="indefinite" rotate="0" path="{d}V1500"/></g>')
    return p


PAPERS = ["The Times of India", "News18 Hindi", "Amar Ujala", "Hindustan", "Prabhat Khabar", "Moneycontrol", "Avenue Mail", "Lok Alok News"]


def papers():
    p = Pic(1090, "The bookstall. 64 clippings, from " + ", ".join(PAPERS) + ". Tap to open the press archive.", 28, "#3A2418")
    p.add(f'<rect width="800" height="1090" fill="{p.grad((0, "#0A1838"), (.05, "#5A3420"), (1, "#2A170E"))}"/>')
    p.add("".join(f'<path d="M{i * 80} 50H{i * 80 + 80}V120Q{i * 80 + 40} 160 {i * 80} 120Z" fill="{RED if i % 2 else CREAM}"/>' for i in range(10)), p.text(400, 240, "The bookstall", 78, "R", CREAM, "middle"), p.text(400, 288, "64 clippings, all in one archive", 36, "B", YEL, "middle"), '<path d="M0 330Q400 352 800 330M0 636Q400 658 800 636" stroke="#C9B08A" stroke-width="5" fill="none"/>')
    for i, n in enumerate(PAPERS):
        x, y = 24 + (i % 4) * 192, 336 + (i // 4) * 306 + (8 if i % 4 in (1, 2) else 0); s = p.anim("50%{transform:rotate(" + str((-1) ** i * 2.4) + "deg)}", 2.6 + (i % 3) * .5, "ease-in-out infinite", -i * .4, origin="50% 0%"); ls = p.wrap(n, 35, 150, "R")
        p.add(f'<g class="{s}"><rect x="{x + 6}" y="{y + 14}" width="176" height="262" fill="#000" opacity=".3"/><rect x="{x}" y="{y + 6}" width="176" height="262" fill="#F6EFDD"/>', *(p.text(x + 88, y + 50 + j * 36, l, min(35, p.fit(l, 35, 156)), "R", INK, "middle") for j, l in enumerate(ls)))
        q = y + 34 + len(ls) * 36; p.add(f'<path d="M{x + 12} {q}h152" stroke="{INK}" stroke-width="3"/><rect x="{x + 12}" y="{q + 10}" width="72" height="62" fill="#B9AE96"/><circle cx="{x + 48}" cy="{q + 32}" r="12" fill="#6A6050"/><path d="M{x + 26} {q + 72}q22-34 44 0Z" fill="#6A6050"/><g stroke="#A89E88" stroke-width="5">' + "".join(f'<path d="M{x + 94} {q + 14 + j * 14}h{70 - (j % 3) * 12}"/>' for j in range(5)) + "".join(f'<path d="M{x + 12} {q + 88 + j * 14}h{152 - (j % 3) * 20}"/>' for j in range(int((y + 256 - q - 88) // 14))) + f'</g><path d="M{x + 80} {y - 6}h16v28h-16Z" fill="#D9A15F"/></g>')
    a = p.anim("50%{transform:translateX(8px)}", 1.3, "ease-in-out infinite")
    p.add(f'<rect x="60" y="968" width="680" height="82" rx="12" fill="{YEL}"/>', p.text(382, 1023, "Open the press archive", 46, "B", INK, "middle"), f'<path d="M644 1008h36m-14-14l14 14-14 14" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round" class="{a}"/>'); return p


def asteroids():
    p = Pic(1070, "4 to 28 January 2027. He leads a team searching real telescope images for asteroids, with the International Astronomical Search Collaboration, a NASA citizen science programme. One of the dots in this sky is moving.", 29)
    p.sky(0, 1070); p.stars(330, 830); t = p.anim("from{transform:rotate(0)}to{transform:rotate(360deg)}", 240)
    p.add(f'<path d="M-100 700Q300 300 900 60L900 260Q360 460-100 860Z" fill="#8A8CF0" opacity=".1"/>', p.text(400, 130, "One of these is moving", 68, "R", CREAM, "middle"), p.text(400, 180, "4 to 28 January 2027", 40, "V", YEL, "middle"))
    mv = p.anim("0%{transform:translate(0,0)}25%{transform:translate(70px,26px)}50%{transform:translate(140px,52px)}75%{transform:translate(210px,78px)}100%{transform:translate(280px,104px)}", 6, "steps(1,end) infinite"); bl = p.anim("0%,55%{opacity:0}65%,100%{opacity:1}", 1.5)
    p.add(f'<path d="M300 330l280 104" stroke="{YEL}" stroke-width="3" stroke-dasharray="4 12" opacity=".5"/><g class="{mv}"><circle cx="300" cy="330" r="8" fill="#fff"/><g class="{bl}" stroke="{YEL}" stroke-width="5" fill="none"><path d="M268 316v-18h18M332 316v-18h-18M268 344v18h18M332 344v18h-18"/></g></g>')
    sh = p.anim("0%,72%{stroke-dashoffset:220;opacity:0}74%{opacity:1}82%,100%{stroke-dashoffset:-220;opacity:0}", 7); p.add(f'<path d="M700 230L520 330" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-dasharray="220" opacity="0" class="{sh}"/>')
    p.add(p.hills(690, 46, "#0B0D2A", 90, 31, 1040), f'<path d="M0 760Q400 690 800 760V1070H0Z" fill="#070818"/>')
    p.add('<g transform="translate(470 560)"><path d="M0 150L-40 210M0 150L46 210M0 150V214" stroke="#C9C6E6" stroke-width="10" stroke-linecap="round"/><g transform="rotate(-38 0 140)"><rect x="-110" y="116" width="230" height="46" rx="8" fill="#E9ECF8"/><rect x="104" y="108" width="34" height="62" rx="6" fill="#E0303A"/><rect x="-140" y="128" width="34" height="22" fill="#23203C"/></g></g>', p.boy(330, 612, 1.05))
    y = p.para(400, 846, "He’ll lead a team searching real telescope images for asteroids, with IASC, a NASA citizen science programme.", 34, 680, anchor="middle"); p.para(400, y + 10, "What they find is reported to the Minor Planet Center.", 29, 740, fill="#C9C6E6", anchor="middle"); return p


POSTS = [("grant", "The day the grant came, I missed five periods", "#E0303A", "the-day-the-grant-came"), ("friend", "My friend copied my website, so I copied his", "#1F6F78", "my-friend-copied-my-website"), ("claude", "Claude vs Claude: the art of using AI", "#B8650B", "claude-vs-claude"), ("iit", "IIT se bacche aa rahe hain", "#5A2E9E", "iit-se-bacche-aa-rahe-hain"), ("funded", "Why someone funded a thing that doesn’t exist yet", "#2C6E3A", "funded-before-it-exists"), ("compete", None, "#1B3F94", "competing-against-iits")]


def luggage():
    p = Pic(330, "Unclaimed luggage. Six blog posts. Open one.", 30)
    p.sky(.5, 330); p.stars(40, 160, op=.7); p.add(p.text(400, 150, "Things he carries", 88, "R", CREAM, "middle")); p.para(400, 210, "Six bags, six blog posts. Open one.", 36, 700, anchor="middle", fill="#FFD9B0"); return p


def bag(i):
    k, title, col, slug = POSTS[i]
    if not title:
        title = BLOG6
    p = Pic(380, "Blog post: " + title, 50 + i, w=400); t, b = sky(.5 + (i // 2) * .05)
    p.add(f'<rect width="400" height="380" fill="{sky(.5)[1]}"/><rect y="336" width="400" height="16" fill="#C88A4A"/><rect y="352" width="400" height="28" fill="{lerp_hex(sky(.5)[1], "#000000", .3)}"/>')
    h = p.anim("0%,80%,100%{transform:translateY(0) rotate(0)}85%{transform:translateY(-9px) rotate(-1.500deg)}90%{transform:translateY(0) rotate(1deg)}", 5.5, "ease-in-out infinite", -i * .9, origin="50% 100%")
    dk = lerp_hex(col, "#000000", .35)
    p.add(f'<g class="{h}"><path d="M150 70V44Q150 28 166 28H234Q250 28 250 44V70" fill="none" stroke="{dk}" stroke-width="13"/><rect x="22" y="64" width="356" height="272" rx="26" fill="{col}"/><path d="M22 110H378M22 296H378" stroke="{dk}" stroke-width="7"/><g fill="{YEL}"><rect x="76" y="98" width="34" height="26" rx="5"/><rect x="290" y="98" width="34" height="26" rx="5"/></g><g transform="rotate({(-1) ** i * 1.6} 200 205)"><rect x="44" y="136" width="312" height="150" rx="8" fill="{CREAM}"/>')
    ls = p.wrap(title, 33, 280, "B"); y0 = 211 - (len(ls) - 1) * 18 + 9
    p.add(*(p.text(200, y0 + j * 37, l, 33, "B", INK, "middle") for j, l in enumerate(ls)), "</g></g>"); return p


def sunrise():
    p = Pic(1330, "Sunrise. The train has stopped where the track ends. The boy is laying the next piece himself. It reads: This is where the track ends. He’s building the rest.", 33, "#7A4C9C")
    p.add(f'<rect width="800" height="860" fill="{p.grad((0, lerp_hex(sky(.5)[1], "#000000", .3)), (.14, "#6B3A86"), (.45, "#D9607A"), (.75, "#FF9A5C"), (1, "#FFD98A"))}"/>')
    p.stars(40, 200, op=.6)
    up = p.enter("transform:translateY(190px)", 9, .4, "cubic-bezier(.2,.6,.3,1)"); ry = p.anim("to{transform:rotate(360deg)}", 90, origin="50% 50%"); br = p.anim("50%{transform:scale(1.06)}", 5, "ease-in-out infinite", origin="50% 50%")
    rays = "".join(f'<path d="M400 620L{400 + 900 * math.cos(a):.0f} {620 + 900 * math.sin(a):.0f}L{400 + 900 * math.cos(a + .1):.0f} {620 + 900 * math.sin(a + .1):.0f}Z"/>' for a in [i * math.pi / 12 for i in range(24)])
    p.add(f'<g clip-path="{p.clip(chr(60) + "rect width=" + chr(34) + "800" + chr(34) + " height=" + chr(34) + "760" + chr(34) + "/>")}"><g class="{up}"><g fill="#FFF1B8" opacity=".16" class="{ry}">{rays}</g><circle cx="400" cy="620" r="430" fill="{p.glow("#FFF4C0", .95)}" class="{br}"/><circle cx="400" cy="620" r="126" fill="#FFF8DC"/></g></g>')
    for i, (y, s, d) in enumerate(((330, 1, 60), (400, .7, 46), (470, 1.2, 74))):
        c = p.anim("from{transform:translateX(-300px)}to{transform:translateX(1000px)}", d, delay=-d * (.3 + i * .24)); p.add(f'<g class="{c}"><path d="M0 {y}q10-26 40-22 14-26 48-16 34-12 44 18 34 0 34 20Z" fill="#FFE3D0" opacity=".55" transform="scale({s} 1)"/></g>')
    for i in range(5):
        c = p.anim(f"from{{transform:translate(-160px,{i * 6}px)}}to{{transform:translate(960px,{-90 - i * 12}px)}}", 26 + i * 2, delay=-8 - i * 1.4); f = p.anim("50%{transform:scaleY(.25)}", .5, "ease-in-out infinite", -i * .1, origin="50% 100%", fast=True)
        p.add(f'<g class="{c}"><path d="M0 {330 + i * 22}q12-14 22 0 10-14 22 0" fill="none" stroke="#5A2A5C" stroke-width="5" stroke-linecap="round" class="{f}"/></g>')
    p.add('<path d="M0 700Q120 640 240 690T480 680 800 660V900H0Z" fill="#C2556E"/><path d="M0 740Q200 690 420 742T800 716V900H0Z" fill="#8A3A66"/>')
    p.add(f'<path d="M0 790Q400 744 800 790V1330H0Z" fill="{p.grad((0, "#5A2656"), (.35, "#3A1A48"), (1, "#1A1230"))}"/>')
    # finished track runs up from the reader, the rest is still a plan
    def at(t):  # t = 0 near, 1 horizon
        y = 1330 - 560 * t; w = 250 * (1 - t) ** 1.25 + 7; return 400, y, w
    o = []; q = 0
    for i in range(26):
        t = 1 - .885 ** i; x, y, w = at(t)
        if t < .5:
            o.append(f'<rect x="{x - w * 1.28:.0f}" y="{y:.0f}" width="{w * 2.56:.0f}" height="{max(3, 25 * (1 - t) ** 1.4):.0f}" rx="3" fill="#8A5A34"/>')
        elif t < .97:
            q += 1; c = p.anim(f"0%,{q * 7}%{{opacity:.12}}{q * 7 + 4}%,92%{{opacity:1}}100%{{opacity:.12}}", 9); o.append(f'<rect x="{x - w * 1.28:.0f}" y="{y:.0f}" width="{w * 2.56:.0f}" height="{max(2, 25 * (1 - t) ** 1.4):.0f}" rx="2" fill="none" stroke="#FFF4DC" stroke-width="2.500" class="{c}"/>')
    side = lambda s, a, b: " ".join(f"{400 + s * at(a + (b - a) * i / 20)[2]:.0f},{at(a + (b - a) * i / 20)[1]:.0f}" for i in range(21))
    p.add(*o)
    for s in (-1, 1):
        a = side(s, 0, .5).split(); b = side(s * 1.09, 0, .5).split()[::-1]; p.add(f'<path d="M{" ".join(a + b)}Z" fill="#E9ECF8"/>')
        c = p.anim("0%{stroke-dashoffset:300}80%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:300}", 9); p.add(f'<path d="M{side(s, .5, .985)}" fill="none" stroke="#FFF4DC" stroke-width="3.500" stroke-dasharray="300" class="{c}"/>')
    # the boy, with a hammer
    x, y, w = at(.5); hm = p.anim("0%,100%{transform:rotate(-46deg)}38%{transform:rotate(-58deg)}50%{transform:rotate(18deg)}60%{transform:rotate(2deg)}", 1.5, "ease-in infinite", origin="0% 100%"); sp = p.anim("0%,49%{opacity:0;transform:scale(.3)}52%{opacity:1;transform:scale(1)}66%,100%{opacity:0;transform:scale(1.5)}", 1.5, origin="50% 50%")
    p.add(f'<circle cx="{x}" cy="{y - 90:.0f}" r="210" fill="{p.glow("#FFE9A8", .4)}"/>', p.boy(x - 28, y - 190, 1.28, shirt="#F4F1FF"), f'<g transform="translate({x - 14} {y - 88:.0f})"><g class="{hm}"><path d="M0 0L66-34" stroke="#D99A6C" stroke-width="13" stroke-linecap="round"/><path d="M44-23L112-58" stroke="#8A5A34" stroke-width="9" stroke-linecap="round"/><rect x="98" y="-88" width="26" height="60" rx="5" fill="#C9CCDA" transform="rotate(-27 111 -58)"/></g></g><g transform="translate({x + 92} {y - 14:.0f})"><g class="{sp}" stroke="{YEL}" stroke-width="6" stroke-linecap="round"><path d="M0-26v-16M22-18l13-13M-22-18l-13-13M30 0h16M-30 0h-16"/></g></g>')
    p.add(f'<rect y="1150" width="800" height="180" fill="{p.grad((0, "#1A1230", 0), (.35, "#1A1230", .9), (1, "#1A1230"))}"/>')
    p.add(p.text(400, 130, "This is where", 82, "R", CREAM, "middle"), p.text(400, 212, "the track ends.", 82, "R", CREAM, "middle"), p.text(400, 1276, "He’s building the rest.", 74, "R", YEL, "middle", p.enter("opacity:0;transform:translateY(20px)", 2, 2.5, "ease-out"))); return p


SIGNS = [("sign-portfolio", "The whole website", 800, "f"), ("sign-30", "30 seconds", 400, "l"), ("sign-blog", "The blog", 400, "r"), ("sign-linkedin", "LinkedIn", 400, "l"), ("sign-email", "Email him", 400, "r")]


def sign(label, w, side):
    p = Pic(128, label, 1, "#1A1230", w); x0, x1 = (24 if side != "r" else 10), (w - 24 if side != "l" else w - 10); m = (x0 + x1) / 2
    p.add(f'<rect x="{x0}" y="8" width="{x1 - x0}" height="106" rx="12" fill="{YEL}"/><rect x="{x0 + 8}" y="16" width="{x1 - x0 - 16}" height="90" rx="6" fill="none" stroke="{INK}" stroke-width="4"/>', p.text(m, 80, label, 60 if w > 500 else 50, "B", INK, "middle")); return p


def tail():
    p = Pic(170, "The red tail lamp of the train, getting smaller. Drawn by hand in code, with no templates.", 35, "#1A1230"); a = p.anim("50%{opacity:.25}", 1.8, "ease-in-out infinite")
    p.add(f'<circle cx="400" cy="62" r="90" fill="{p.glow("#FF3A3A", .8)}" class="{a}"/><circle cx="400" cy="62" r="13" fill="#FF6A6A"/><circle cx="400" cy="62" r="25" fill="none" stroke="#5A2A40" stroke-width="7"/>', p.text(400, 142, "Jamshedpur, outward", 40, "R", "#C9C6E6", "middle")); return p


import re
BLOG6 = "Competing against IITs while still in school"
P_ = functools.partial
SCENES = [("07-portrait", portrait), ("08-boarding", boarding)]
SCENES += [(f"c{i + 1:02d}-{c[0]}", P_(coach, i)) for i, c in enumerate(COACHES)]
SCENES += [("plate-open", P_(plate, "Open it", 400, "l")), ("plate-code", P_(plate, "The code", 400, "r")), ("plate-code-wide", P_(plate, "See the code", 800, "f"))]
SCENES += [(f"g{i + 1}-{g[0]}", P_(goods, i)) for i, g in enumerate(GOODS)]
SCENES += [("10-engine", engine), ("11-lab", lab), ("12-chart", chart), ("13-crew", crew), ("14-route", route), ("15-papers", papers), ("16-asteroids", asteroids), ("17-luggage", luggage)]
SCENES += [(f"b{i + 1}-{b[0]}", P_(bag, i)) for i, b in enumerate(POSTS)]
SCENES += [("18-sunrise", sunrise)] + [(n, P_(sign, l, w, s)) for n, l, w, s in SIGNS] + [("19-tail", tail)]
