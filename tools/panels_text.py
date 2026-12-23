"""The clickable link chips."""

from theme import INK, a11y, base_css, corners, defs, svg, sweep


def chip(label, width=None, height=42):
    """A small clickable button - the markdown wraps each one in an anchor."""
    uid = "c" + "".join(ch for ch in label.lower() if ch.isalnum())[:8]
    w = width or int(len(label) * 8.4 + 48)
    body = f"""{defs(uid, 2.0)}
{a11y(label, f"Button linking to {label}.")}
  <rect width="{w}" height="{height}" fill="#000000"/>
{corners(1, 1, w - 2, height - 2, 10, INK, 1.3, 0.85)}
  <rect x="18" y="{height / 2 - 2.5}" width="5" height="5" fill="{INK}">
    <animate attributeName="opacity" values="1;.2;1" dur="2.6s" repeatCount="indefinite"/>
  </rect>
  <text x="33" y="{height / 2 + 4.5}" font-size="12" font-weight="bold" fill="{INK}"
        letter-spacing="1.4">{label}</text>
{sweep(uid, w, height, cycle=9, phase=0.0, band=90, peak=0.16)}
"""
    return svg(w, height, body, base_css())
