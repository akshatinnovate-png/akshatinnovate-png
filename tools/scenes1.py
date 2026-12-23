"""Platform, ticket, first light, window seat, arrivals, pantry."""
import math
from lib import *


def platform():
    p = Pic(1000, "Night at Jamshedpur station. A yellow station board reads Akshat Sarkar, in Hindi and English. A boy with a backpack waits as the night train pulls in.", 7)
    p.sky(0, 640); p.stars(130, 470)
    m = p.glow("#FFF3C4", .8)
    p.add(f'<circle cx="650" cy="120" r="150" fill="{m}"/><circle cx="650" cy="120" r="44" fill="#FFF6D8"/><g fill="#E9DDB0"><circle cx="636" cy="108" r="9"/><circle cx="664" cy="131" r="6"/><circle cx="656" cy="100" r="4"/></g>')
    # the steel city
    f = p.glow("#FF7A2E", .95); pulse = p.anim("50%{opacity:.45}", 4.2, "ease-in-out infinite")
    p.add(f'<ellipse cx="190" cy="560" rx="330" ry="150" fill="{f}" class="{pulse}"/><ellipse cx="560" cy="575" rx="220" ry="90" fill="{f}" opacity=".5"/>')
    p.add(p.smoke(118, 392, "#8D86C4"), p.smoke(214, 424, "#8D86C4", dur=11), p.smoke(520, 440, "#8D86C4", dur=10))
    p.add('<path d="M0 640V560H40V520H84V560H100L106 396H130L136 560H176V500H200L204 428H226L230 500H262V545L300 520V545L338 520V545L376 520V560H420V480H444V452H476V480H500L506 444H534L540 560H600V530H640V505H690V560H740V540H800V640Z" fill="#0B0D26"/>')
    p.add('<g fill="#FFB65C">' + "".join(f'<rect x="{x}" y="{y}" width="7" height="9"/>' for x, y in [(50, 575), (70, 575), (150, 580), (184, 520), (184, 545), (245, 520), (430, 500), (456, 500), (430, 530), (610, 550), (655, 525), (672, 548), (755, 565), (560, 590), (320, 580)]) + "</g>")
    # wires
    p.add('<path d="M0 60Q200 96 400 60T800 60M0 88H800" fill="none" stroke="#4B4A7E" stroke-width="2.500"/><path d="M60 0V640M740 0V640" stroke="#090B20" stroke-width="13"/><path d="M60 40H240M740 40H560" stroke="#090B20" stroke-width="9"/>')
    # station board
    sw = p.enter("transform:translateY(-30px);opacity:0", .9, .1)
    lamp = p.glow("#FFE9A8", .75); fl = p.anim("0%,41%,43%,46%,48%,100%{opacity:1}42%,47%{opacity:.35}", 7)
    p.add(f'<g class="{sw}"><path d="M150 300V700M650 300V700" stroke="#C9C6E6" stroke-width="16"/><rect x="82" y="212" width="636" height="280" rx="14" fill="{INK}"/><rect x="92" y="222" width="616" height="260" rx="8" fill="{YEL}"/><rect x="104" y="234" width="592" height="236" rx="4" fill="none" stroke="{INK}" stroke-width="5"/>',
          p.text(400, 312, "अक्षत सरकार", 68, "D", INK, "middle"), p.text(400, 393, "AKSHAT SARKAR", 78, "B", INK, "middle"),
          f'<path d="M150 412H650" stroke="{INK}" stroke-width="3"/>', p.text(400, 449, "Jamshedpur, Jharkhand, India", 31, "B", INK, "middle"), "</g>")
    p.add(f'<g class="{fl}"><path d="M400 150L60 520H740Z" fill="{p.grad((0, "#FFF0B8", .3), (1, "#FFF0B8", 0))}"/><ellipse cx="400" cy="166" rx="120" ry="70" fill="{lamp}"/></g><path d="M400 0V140" stroke="#090B20" stroke-width="7"/><path d="M346 166Q350 134 400 134T454 166Z" fill="#20224A"/><path d="M352 166H448" stroke="#FFF6D0" stroke-width="7" stroke-linecap="round"/>')
    for i, (rx, d) in enumerate([(52, 3.1), (34, 2.3), (70, 4.4)]):
        c = p.anim(f"to{{transform:rotate({360 if i % 2 else -360}deg)}}", d, "linear infinite", -i)
        p.add(f'<g transform="translate(400 {176 + i * 10}) scale(1 .5)"><g class="{c}"><circle cx="{rx}" r="3" fill="#fff"/><circle cx="-{rx}" r="0"/></g></g>')
    # platform
    p.add(f'<rect y="640" width="800" height="120" fill="{p.grad((0, "#3A3768"), (1, "#26244C"))}"/><path d="M0 660H800M0 690H800" stroke="#2C2A56" stroke-width="3"/><rect y="722" width="800" height="16" fill="{YEL}"/><rect y="722" width="800" height="16" fill="none" stroke="#B98A00" stroke-dasharray="10 10" stroke-width="0"/><rect y="738" width="800" height="22" fill="#15142E"/>')
    p.add(p.boy(560, 545, 1.12))
    # bench and dog
    tail = p.anim("50%{transform:rotate(22deg)}", .7, "ease-in-out infinite", origin="0% 100%", fast=True)
    p.add(f'<g fill="#15142E"><rect x="196" y="655" width="150" height="10" rx="4"/><rect x="208" y="665" width="8" height="38"/><rect x="326" y="665" width="8" height="38"/></g><g fill="#D9A15F"><ellipse cx="452" cy="694" rx="34" ry="13"/><circle cx="420" cy="683" r="12"/><path d="M412 674l3-12 8 9Z"/><path d="M484 690q18-4 18-20" fill="none" stroke="#D9A15F" stroke-width="6" stroke-linecap="round" class="{tail}"/></g>')
    # the train slides in
    c = p.enter("transform:translateX(980px)", 6.5, .6, "cubic-bezier(.12,.62,.2,1)")
    beam = p.grad((0, "#FFF4C2", 0), (1, "#FFF4C2", .75), x2=1, y2=0)
    p.add('<rect y="760" width="800" height="240" fill="#0A0A1E"/>'); 
    p.add('<rect y="960" width="800" height="9" fill="#B9B4D6"/>' + "".join(f'<rect x="{x}" y="969" width="40" height="10" fill="#38345C"/>' for x in range(0, 800, 78)))
    p.add(f'<g class="{c}"><path d="M150 872L-320 760V985Z" fill="{beam}"/><path d="M128 930V850Q132 790 206 780H820V930Z" fill="{RED}"/><path d="M128 880H820V904H128Z" fill="{CREAM}"/><path d="M152 838Q158 802 208 798H246V850H150Z" fill="#101432"/><path d="M164 836Q172 812 206 808" stroke="#7FB6E8" stroke-width="5" fill="none"/><path d="M118 930H820V946H118Z" fill="#23203C"/><circle cx="146" cy="872" r="15" fill="#FFF8D8"/>',
          *(f'<rect x="{x}" y="800" width="66" height="50" rx="7" fill="#FFDE8A"/><path d="M{x} 832h66" stroke="#D99B2B" stroke-width="3"/>' for x in (470, 556, 642, 728)),
          p.text(276, 842, "2023 UP", 40, "B", CREAM), p.text(170, 901, "JAMSHEDPUR", 24, "B", RED), p.text(470, 901, "OUTWARD", 24, "B", RED), '<path d="M306 893H452M440 885l13 8-13 8" stroke="#E0303A" stroke-width="4" fill="none"/>',
          '<path d="M330 780l30-22 30 22M334 758H386" stroke="#C9C6E6" stroke-width="5" fill="none"/>', *(p.wheel(x, 942, 24, 1.6) for x in (190, 256, 380, 446, 600, 666, 760)), "</g>")
    sp = p.anim("0%,86%,90%,100%{opacity:0}87%,89%{opacity:1}", 5.3, delay=5)
    p.add(f'<g class="{sp}" opacity="0"><circle cx="360" cy="757" r="60" fill="{p.glow("#9FE0FF", 1)}"/><path d="M360 757l-14-16M360 757l16-14M360 757l3-20" stroke="#fff" stroke-width="3"/></g>')
    # moving-message display
    msg = "THE NIGHT TRAIN TO A PLACE THAT ISN'T BUILT YET IS NOW ARRIVING ON PLATFORM 9   ***   "
    w = p.width(msg, 40, "V"); cl = p.clip('<rect x="100" y="520" width="380" height="54"/>')
    mv = p.anim(f"to{{transform:translateX(-{w:.0f}px)}}", 19)
    p.add(f'<rect x="90" y="512" width="400" height="66" rx="8" fill="#05060F" stroke="#34335F" stroke-width="5"/><g clip-path="{cl}"><g class="{mv}">', p.text(110, 560, msg, 40, "V", AMBER, extra='xml:space="preserve"'), p.text(110 + round(w), 560, msg, 40, "V", AMBER, extra='xml:space="preserve"'), "</g></g>")
    return p


def ticket():
    p = Pic(850, "A railway ticket. Passenger: Akshat Sarkar. Class: 9. School: Gulmohur High School. From: Jamshedpur. Boarded: 2023, in Class 6. Works on AI, robotics and edge systems. DeepTech founder and AI researcher. Going to: not built yet. Status: confirmed.", 3, "#0A0A1E")
    p.add(f'<rect width="800" height="850" fill="{p.grad((0, "#0A0A1E"), (1, "#1C1A40"))}"/>')
    g = p.glow("#FFB347", .32); p.add(f'<ellipse cx="400" cy="420" rx="520" ry="420" fill="{g}"/>')
    c = p.enter("transform:translateY(-760px)", 2.2, .3, "steps(26,end)")
    clip = p.clip('<rect y="36" width="800" height="814"/>')
    p.add(f'<g clip-path="{clip}"><g class="{c}"><g transform="rotate(-1.600 400 430)">')
    edge = "M62 60H738" + "".join(f"q-13 13 0 26" for _ in range(27)) + "V780H62" + "".join("q13-13 0-26" for _ in range(27)) + "Z"
    p.add(f'<path d="{edge}" fill="#000" opacity=".45" transform="translate(9 14)"/><path d="{edge}" fill="#FFEFC9"/>')
    p.add('<g fill="none" stroke="#F3B98B" stroke-width="1.500" opacity=".7">' + "".join(f'<path d="M80 {150 + i * 24}' + "".join(f"q26 {(-1) ** (j + i) * 15} 52 0" for j in range(12)) + '"/>' for i in range(26)) + "</g>")
    p.add(f'<rect x="80" y="78" width="640" height="76" fill="{RED}"/>', p.text(100, 131, "NIGHT TRAIN", 50, "B", "#FFEFC9"), p.text(700, 131, "No. 2023", 44, "V", "#FFEFC9", "end"))
    def f(x, y, k, v, size=46, face="B", col=INK):
        p.add(p.text(x, y, k, 27, "V", "#A5472B"), p.text(x, y + size * .98, v, size, face, col))
    f(100, 198, "PASSENGER", "Akshat Sarkar", 62, "R"); f(560, 198, "CLASS", "9", 128, "R", RED)
    f(100, 306, "FROM", "Jamshedpur", 42); f(100, 394, "SCHOOL", "Gulmohur High School", 42); f(100, 482, "BOARDED", "2023, in Class 6", 42)
    f(100, 570, "TRAVELLING AS", "DeepTech founder, AI researcher", 42); f(100, 658, "GOING TO", "A place that isn’t built yet", 42)
    p.add('<path d="M80 736H720" stroke="#A5472B" stroke-width="3" stroke-dasharray="9 8"/>')
    x = 100
    while x < 560:
        w = p.r.choice([2, 3, 5, 7]); p.add(f'<rect x="{x}" y="746" width="{w}" height="22" fill="{INK}"/>'); x += w + p.r.choice([3, 4, 6])
    st = p.enter("transform:scale(3.4);opacity:0", .35, 2.7, "cubic-bezier(.5,0,.9,.5)", "50% 50%")
    p.add(f'<g transform="rotate(-13 590 470)"><g class="{st}"><rect x="440" y="415" width="290" height="96" rx="12" fill="none" stroke="#1D54B4" stroke-width="8"/>', p.text(585, 486, "CONFIRMED", 58, "B", "#1D54B4", "middle"), "</g></g>")
    p.add('</g></g></g><rect y="0" width="800" height="36" fill="#05050F"/><rect x="40" y="24" width="720" height="14" rx="7" fill="#3B3866"/>')
    return p


def firstlight():
    p = Pic(1120, "2023. The school lab opened when he was eleven. A circuit diagram showed three wires going into one hole. He and a teacher were sure it was wrong. It wasn't. A single LED lights up.", 5, "#1C1A40")
    p.add(f'<rect width="800" height="1120" fill="{p.grad((0, "#1C1A40"), (.5, "#0B0B22"), (1, "#120E26"))}"/>')
    on = p.anim("0%,22%{opacity:0}23%{opacity:1}24%{opacity:.2}26%,94%{opacity:1}100%{opacity:0}", 11, "linear infinite")
    p.add(f'<circle cx="400" cy="640" r="560" fill="{p.glow("#FFB52E", .62)}" class="{on}"/>')
    p.add(p.text(400, 128, "2023", 150, "R", YEL, "middle"))
    p.para(400, 192, "The school opened a lab. He was eleven, and he thought a breadboard was just a piece of plastic with holes in it.", 33, 640, anchor="middle")
    # breadboard
    p.add('<rect x="96" y="700" width="620" height="236" rx="16" fill="#000" opacity=".5"/><rect x="88" y="690" width="624" height="236" rx="16" fill="#F2EEE4"/><rect x="88" y="796" width="624" height="24" fill="#D8D2C2"/><path d="M108 712H692" stroke="#E0303A" stroke-width="4"/><path d="M108 904H692" stroke="#2C6BD6" stroke-width="4"/>')
    p.add('<g fill="#3A3648">' + "".join(f'<rect x="{x}" y="{y}" width="10" height="10" rx="2"/>' for x in range(116, 690, 27) for y in (728, 750, 772, 832, 854, 876)) + "</g>")
    # three wires, one hole
    hole = (391, 777)
    for i, (d, col) in enumerate([("M-20 560C140 520 250 600 391 777", "#E0303A"), ("M-20 960C120 985 260 930 391 777", "#23A36B"), ("M820 950C660 990 480 930 391 777", "#2C6BD6")]):
        L = 760; c = p.enter(f"stroke-dashoffset:{L}", 1.3, .4 + i * .7, "ease-in-out")
        p.add(f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="17" transform="translate(5 9)"/><path d="{d}" fill="none" stroke="{col}" stroke-width="15" stroke-linecap="round" stroke-dasharray="{L}" class="{c}"/>')
    # the led
    p.add(f'<path d="M388 777V676M412 777V676" stroke="#C9C6D6" stroke-width="6"/><path d="M362 676V622Q362 578 400 578T438 622V676Z" fill="#7A4A12"/><rect x="354" y="668" width="92" height="16" rx="6" fill="#5C360B"/><circle cx="{hole[0]}" cy="{hole[1]}" r="17" fill="none" stroke="{RED}" stroke-width="6"/>')
    p.add(f'<g class="{on}"><path d="M362 676V622Q362 578 400 578T438 622V676Z" fill="#FFC73A"/><rect x="354" y="668" width="92" height="16" rx="6" fill="#F29A1F"/><circle cx="400" cy="622" r="130" fill="{p.glow("#FFF4C0", 1)}"/><g stroke="#FFE28A" stroke-width="7" stroke-linecap="round">' + "".join(f'<path d="M{400 + math.cos(a) * 92:.0f} {625 + math.sin(a) * 92:.0f}L{400 + math.cos(a) * 122:.0f} {625 + math.sin(a) * 122:.0f}"/>' for a in [math.pi + i * math.pi / 6 for i in range(7)]) + "</g></g>")
    y = p.para(400, 392, "Then he saw a diagram with three wires going into one hole. He was sure it was wrong. So was his teacher.", 33, 640, anchor="middle")
    p.add(p.text(400, 1062, "It wasn’t wrong.", 74, "R", CREAM, "middle"))
    return p


def window():
    p = Pic(1050, "Inside the train at night. A boy with a laptop sits at the window while hills, trees and the moon go by.", 11, "#5B2A2A")
    p.add(f'<rect width="800" height="1050" fill="{p.grad((0, "#120E26"), (.05, "#4A2230"), (1, "#7A3A34"))}"/>', '<g stroke="#4A2230" stroke-width="3" opacity=".7">' + "".join(f'<path d="M{x} 40V1050"/>' for x in range(50, 800, 100)) + "</g>")
    box = '<rect x="70" y="90" width="660" height="520" rx="46"/>'
    p.add(f'<rect x="44" y="64" width="712" height="572" rx="66" fill="#2A1420"/><rect x="54" y="74" width="692" height="552" rx="58" fill="#C9B9A6"/><g clip-path="{p.clip(box)}">')
    p.sky(.2, 540, 80); p.stars(90, 330, 90)
    p.add(f'<circle cx="250" cy="210" r="130" fill="{p.glow("#FFF3C4", .7)}"/><circle cx="250" cy="210" r="36" fill="#FFF6D8"/>')
    p.add(p.hills(420, 60, "#2A2563", 60, 2, 640), p.hills(480, 45, "#1C1A4C", 30, 5, 640))
    tree = lambda x, h, r: f'<path d="M{x} 560v-{h}" stroke="#0E0D2C" stroke-width="8"/><circle cx="{x}" cy="{560 - h}" r="{r}"/><circle cx="{x - r * .7:.0f}" cy="{570 - h}" r="{r * .7:.0f}"/><circle cx="{x + r * .7:.0f}" cy="{570 - h}" r="{r * .7:.0f}"/>'
    palm = lambda x, h: f'<path d="M{x} 560q8-{h // 2} 0-{h}" stroke="#0E0D2C" stroke-width="8" fill="none"/>' + "".join(f'<path d="M{x} {560 - h}q{dx} {dy} {dx * 2} {dy + 26}q-{dx} -18 -{dx * 2} -{dy + 26}" fill="#0E0D2C" stroke="#0E0D2C" stroke-width="3"/>' for dx, dy in ((26, -22), (-26, -22), (30, 2), (-30, 2)))
    hut = lambda x: f'<path d="M{x} 560v-44h70v44Z"/><path d="M{x - 12} 518l47-34 47 34Z"/><rect x="{x + 26}" y="530" width="18" height="16" fill="#FFB347"/>'
    p.add(p.roll(f'<g fill="#0E0D2C"><rect y="556" width="1000" height="90"/>{tree(90, 70, 30)}{palm(230, 120)}{hut(330)}{tree(520, 52, 24)}{palm(640, 96)}{palm(690, 130)}{tree(850, 84, 34)}{hut(900)}</g>', 1000, 9))
    p.add(p.roll('<path d="M40 60V660" stroke="#070718" stroke-width="20"/><path d="M40 150H170" stroke="#070718" stroke-width="10"/>', 1400, 3.4))
    p.add('<path d="M560 60L380 660H500L690 60Z" fill="#fff" opacity=".05"/></g>')
    # curtain
    sway = p.anim("50%{transform:skewX(-2.500deg)}", 3.8, "ease-in-out infinite", origin="50% 0%")
    p.add(f'<rect x="30" y="48" width="740" height="12" rx="6" fill="#D9A441"/><g class="{sway}"><path d="M640 56H764V640Q742 654 722 640T684 640Q700 330 640 56Z" fill="#1F6F78"/><path d="M676 60Q722 340 706 640M716 60Q746 340 738 640" stroke="#165058" stroke-width="6" fill="none"/></g>')
    # passenger and table
    glow = p.glow("#9FE0FF", .75); fl = p.anim("50%{opacity:.6}", 2.6, "ease-in-out infinite")
    br = p.anim("50%{transform:translateY(3px)}", 3.6, "ease-in-out infinite")
    p.add(f'<g class="{br}"><path d="M470 640Q462 500 566 486 676 492 690 640Z" fill="#8C93B8"/><path d="M500 640q0-50 26-74" stroke="#6C7399" stroke-width="7" fill="none"/><path d="M548 500V460H594V500Q572 520 548 500Z" fill="#C58757"/><path d="M516 400q0-60 58-60 56 0 56 62 0 74-56 76-40 0-50-32l-16-4q-6-6 4-22Z" fill="#D99A6C"/><path d="M512 388Q496 330 556 316 640 300 648 372 652 420 626 446 616 450 610 430 616 396 594 386 550 392 512 388Z" fill="#17142A"/><circle cx="610" cy="420" r="11" fill="#D99A6C"/><g fill="none" stroke="#17142A" stroke-width="5"><circle cx="532" cy="412" r="14"/><path d="M546 410L604 406"/></g><circle cx="532" cy="412" r="11" fill="#BFEBFF" opacity=".55" class="{fl}"/></g>')
    p.add(f'<ellipse cx="420" cy="560" rx="170" ry="120" fill="{glow}" class="{fl}"/><path d="M330 632L350 520H470L462 632Z" fill="#CFD3EA" transform="translate(-14 0)"/><circle cx="394" cy="574" r="9" fill="#8C93B8"/>')
    p.add('<rect x="0" y="628" width="800" height="26" fill="#E9C48C"/><rect x="0" y="654" width="800" height="14" fill="#9C6A3C"/><path d="M700 628l-80-12" stroke="#8C93B8" stroke-width="26" stroke-linecap="round" opacity="0"/>')
    # tea that shivers with the train
    j = p.anim("25%{transform:translate(1px,-1.500px)}50%{transform:translate(-1px,0)}75%{transform:translate(1px,1px)}", .34, fast=True)
    p.add(f'<g class="{j}"><path d="M150 560H214L206 628H158Z" fill="#DDF1F5" opacity=".55"/><path d="M153 580H211L206 624H158Z" fill="#B4622A"/><path d="M160 565L166 622" stroke="#fff" stroke-width="4" opacity=".7"/></g>', p.smoke(182, 556, "#fff", 3, 9, 4, 70, 14))
    y = p.para(400, 748, "“In 2024 I started building because I wanted to understand how systems actually work.”", 45, 680, "R", CREAM, 1.2, "middle")
    p.para(400, y + 16, "That took him from software into AI, computer vision, robotics, embedded systems and edge computing.", 30, 660, "A", "#FFD9B0", 1.35, "middle")
    return p


def arrivals():
    p = Pic(1060, "Arrivals board. US$9,500 Emergent Ventures grant. Third at the Perfios hackathon, IIT Bombay Techfest. Global first in coding, International Design Championship. First, Junior Category, Amazon AWS Innovate X. Fifth at Rhapsody 4.0, IISc Bengaluru. All 2026.", 9, "#15142E")
    p.add(f'<rect width="800" height="1060" fill="{p.grad((0, "#7A3A34"), (.05, "#1B1A3C"), (1, "#100F26"))}"/><path d="M150 0V60M650 0V60" stroke="#8D88B4" stroke-width="12"/><rect x="24" y="50" width="752" height="966" rx="20" fill="#08080F" stroke="#4A4778" stroke-width="8"/>')
    p.add(p.text(60, 128, "ARRIVALS", 62, "B", YEL), p.text(740, 128, "2026", 62, "B", YEL, "end"))
    rows = [("$9,500", "Emergent Ventures grant", "George Mason University, USA"), ("3RD", "Perfios Agentic AI, IIT Bombay", "Only school student of 10 finalists"), ("1ST", "Design Championship, Coding", "Global first, for Mercury"), ("1ST", "Amazon AWS Innovate X, Junior", "From over 60,000 entries"), ("5TH", "Rhapsody 4.0, IISc Bengaluru", "Only school student in the ranking")]
    junk = "8K4X2B7N"
    y = 160
    for i, (big, a, b) in enumerate(rows):
        x = 56
        for j, ch in enumerate(big.ljust(6)):
            w, h = 66, 92; d = .3 + i * .35 + j * .09
            p.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#23222F"/>')
            if ch != " ":
                p.add(p.text(x + w / 2, y + 74, ch, 82, "B", "#FFF8E6", "middle"))
                # the flaps that turn before the right letter stays
                for q in range(3):
                    c = p.anim(f"0%{{opacity:1;transform:scaleY(1)}}{12 + q * 6}%{{opacity:1;transform:scaleY(0)}}{12.1 + q * 6}%,100%{{opacity:0;transform:scaleY(0)}}", 1.3 + q * .5, "steps(7,end) backwards", d, origin="50% 50%")
                    p.add(f'<g class="{c}" opacity="0"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#2E2D3E"/>', p.text(x + w / 2, y + 74, junk[(i * 3 + j + q) % 8], 82, "B", "#FFF8E6", "middle"), "</g>")
                # and one that keeps twitching, as they do
                if (i, j) in ((0, 3), (2, 1), (4, 0)):
                    c = p.anim("0%,92%,100%{transform:scaleY(1)}94%{transform:scaleY(0)}96%{transform:scaleY(.6)}", 6 + i, delay=4, origin="50% 0%")
                    p.add(f'<rect x="{x}" y="{y + 46}" width="{w}" height="46" rx="7" fill="#1A1924" opacity=".35" class="{c}"/>')
            p.add(f'<path d="M{x} {y + 46}h{w}" stroke="#08080F" stroke-width="4"/>')
            x += w + 6
        lamp = p.anim("50%{opacity:.2}", 1.6, "steps(1,end) infinite", -i * .4)
        p.add(f'<circle cx="640" cy="{y + 46}" r="13" fill="#46E08A" class="{lamp}"/><circle cx="690" cy="{y + 46}" r="13" fill="#46E08A" class="{lamp}"/>')
        p.add(p.text(58, y + 124, a, 32, "B", AMBER), p.text(742, y + 124, "", 28))
        p.add(p.text(58, y + 152, b, 27, "A", "#C9C6E6"))
        y += 169
    return p


def pantry():
    p = Pic(1230, "The pantry car. TS-GLDC is meant to be a tape of about 50 rupees that shows an LPG leak with no battery, no sensor and no mains power. It is still in research and there is no finished product yet. Funded by a US$9,500 Emergent Ventures grant from the Mercatus Center at George Mason University. INSPIRE MANAK 2025 National Award, DST and NIF India.", 13, "#123B46")
    p.add(f'<rect width="800" height="1230" fill="{p.grad((0, "#100F26"), (.04, "#17505C"), (.62, "#1D6A74"), (1, "#0E3038"))}"/><g stroke="#2C7F8A" stroke-width="2" opacity=".55">' + "".join(f'<path d="M0 {y}H800"/>' for y in range(60, 700, 58)) + "".join(f'<path d="M{x + (30 if (y // 58) % 2 else 0)} {y}v58"/>' for y in range(60, 660, 58) for x in range(0, 800, 116)) + "</g>")
    p.add(p.text(400, 106, "What he’s working on", 66, "R", CREAM, "middle"))
    # shelf, pots, hanging ladles
    sw = p.anim("50%{transform:rotate(7deg)}", 2.2, "ease-in-out infinite", origin="50% 0%", fast=True)
    p.add('<rect x="60" y="180" width="680" height="10" rx="5" fill="#0C2A32"/>' + "".join(f'<g class="{sw}" style="animation-delay:-{i * .3}s"><path d="M{x} 188v66" stroke="#D9DEE6" stroke-width="6"/><circle cx="{x}" cy="268" r="17" fill="#D9DEE6"/></g>' for i, x in enumerate((90, 136, 182, 228))) + '<g fill="#E9A23B"><rect x="590" y="138" width="50" height="42" rx="6"/><rect x="654" y="146" width="44" height="34" rx="6" fill="#E0303A"/></g>')
    # stove, pipe, cylinder
    p.add('<rect y="640" width="800" height="22" fill="#E8EDF0"/><rect y="662" width="800" height="118" fill="#0E3038"/><rect x="430" y="568" width="280" height="72" rx="12" fill="#C9D0D8"/><circle cx="486" cy="606" r="13" fill="#3A4450"/><circle cx="654" cy="606" r="13" fill="#3A4450"/><path d="M462 566h100M590 566h100" stroke="#3A4450" stroke-width="12" stroke-linecap="round"/><path d="M598 556V484H682V556Q640 572 598 556Z" fill="#AEB7C2"/><path d="M590 484h100" stroke="#8C96A3" stroke-width="10" stroke-linecap="round"/>')
    p.add(p.smoke(640, 474, "#fff", 4, 12, 5, 110, 20))
    p.add(f'<path d="M170 360V330H230V360" stroke="#8E1622" stroke-width="13" fill="none"/><rect x="100" y="366" width="200" height="276" rx="58" fill="{RED}"/><path d="M118 400q-6 90 0 190" stroke="#FF8A84" stroke-width="13" stroke-linecap="round" fill="none"/><path d="M100 470H300M100 560H300" stroke="#B01E2B" stroke-width="7"/>', p.text(200, 532, "LPG", 60, "B", CREAM, "middle"))
    p.add('<path d="M200 346V312H400Q420 312 420 340V590H440" fill="none" stroke="#1A1A1A" stroke-width="17" transform="translate(4 6)" opacity=".35"/><path d="M200 346V312H400Q420 312 420 340V590H440" fill="none" stroke="#F08A24" stroke-width="16"/>')
    # the leak, and a tape that turns when it meets it
    for i in range(9):
        a = -.9 + i * .22; c = p.anim(f"0%,30%{{transform:translate(0,0) scale(.2);opacity:0}}36%{{opacity:.7}}80%,100%{{transform:translate({math.cos(a) * 130:.0f}px,{abs(math.sin(a)) * 90 + 90:.0f}px) scale(2.6);opacity:0}}", 9, "ease-out infinite", i * .16, origin="50% 50%")
        p.add(f'<circle cx="330" cy="318" r="17" fill="#B9F08A" opacity="0" class="{c}"/>')
    t = p.anim("0%,38%{fill:#FFF3C4}52%,90%{fill:#8A2BD6}100%{fill:#FFF3C4}", 9)
    p.add(f'<rect x="292" y="292" width="76" height="40" rx="5" fill="#FFF3C4" class="{t}"/><path d="M306 292v40M322 292v40M338 292v40M354 292v40" stroke="#000" stroke-opacity=".14" stroke-width="4"/>')
    ar = p.anim("50%{transform:translateY(-7px)}", 1.4, "ease-in-out infinite")
    p.add(f'<g class="{ar}">', p.text(330, 236, "the tape", 34, "B", YEL, "middle"), f'<path d="M330 248v28M320 267l10 11 10-11" stroke="{YEL}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    # recipe card
    p.add(f'<g transform="rotate(-.8 400 950)"><rect x="56" y="722" width="700" height="470" fill="#000" opacity=".35"/><rect x="48" y="712" width="700" height="470" fill="{CREAM}"/><rect x="340" y="696" width="120" height="34" fill="{YEL}" opacity=".9"/>', p.text(82, 790, "TS-GLDC", 64, "R", RED), p.text(712, 786, "around ₹50", 40, "B", INK, "end"))
    y = p.para(82, 834, "A safety tape meant to show an LPG leak by changing colour. No battery, no sensor, no mains power.", 30, 630, fill=INK)
    y = p.para(82, y + 12, "Still in research. There’s no finished product yet, and this is a drawing of the goal.", 30, 630, "B", RED)
    y = p.para(82, y + 12, "US$9,500 Emergent Ventures grant, Mercatus Center at George Mason University. INSPIRE MANAK 2025 National Award, DST and NIF India.", 28, 630, fill=INK)
    p.add("</g>")
    return p


SCENES = [("01-platform", platform), ("02-ticket", ticket), ("03-first-light", firstlight), ("04-window", window), ("05-arrivals", arrivals), ("06-pantry", pantry)]
