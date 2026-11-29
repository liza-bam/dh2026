"""D19-11. Support paths as designed for EY Digital Hub in 2019: a flowchart with its choices, the platforms and what the employee sees."""
from rich import Rich
from svg import SECOND, INK
from transition import TEAL, TINT
from cards26 import icon
from paths26 import glyph, HAIR, PANEL

W, H = 1100, 940
CX = 330          # centre of the flow
BW, BH = 420, 72  # step boxes
EX = 700          # employee column
FS = 19


def zone(d, y, h, label, fill):
    d.rect(20, y, 640, h, fill, fill, rx=0, sw=0)
    d.el.append(f'<text x="40" y="{y + 32}" font-family="\'Inter\', sans-serif" font-size="15" font-weight="600" '
                f'letter-spacing="1.2" fill="{INK}">{label.upper()}</text>')


def step(d, y, ic, title, sub, logos=()):
    x = CX - BW / 2
    d.rect(x, y, BW, BH, '#fff', HAIR, rx=0, sw=1)
    icon(d, ic, x + 40, y + BH / 2, 26)
    d.t(x + 80, y + 32, title, FS, 600)
    d.t(x + 80, y + 56, sub, 16, 400, fill=SECOND)
    for k, lg in enumerate(logos):
        d.logo(lg, x + BW - 36 - k * 32, y + 8, 26)


def diamond(d, cy, lines, w=270, h=130):
    d.el.append(f'<polygon points="{CX},{cy - h / 2} {CX + w / 2},{cy} {CX},{cy + h / 2} {CX - w / 2},{cy}" '
                f'fill="#fff" stroke="{TEAL}" stroke-width="1.8"/>')
    y0 = cy - (len(lines) - 1) * 11 + 6
    for i, ln in enumerate(lines):
        d.t(CX, y0 + i * 22, ln, 17, 600, anchor='middle')


def tag(d, x, y, s, anchor='start'):
    d.t(x, y, s, 16, 700, anchor=anchor, fill=TEAL)


def sees(d, y_from, x_from, msg):
    """A dashed line to what the employee sees: a Digital Hub notification."""
    d.el.append(f'<path d="M{x_from} {y_from}H{EX - 8}" fill="none" stroke="{TEAL}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    y = y_from - 30
    d.rect(EX, y, 380, 60, '#fff', HAIR, rx=0, sw=1)
    d.rect(EX, y, 4, 60, TEAL, TEAL, rx=0, sw=0)
    glyph(d, 'chat_bubble', EX + 18, y + 9, 15)
    d.el.append(f'<text x="{EX + 40}" y="{y + 22}" font-family="\'Inter\', sans-serif" font-size="14" font-weight="600" '
                f'letter-spacing="1.1" fill="{TEAL}">DIGITAL HUB</text>')
    d.t(EX + 18, y + 46, msg, 16, 600)


def build():
    d = Rich('su19', W, H, 'Support paths, 2019: monitoring and AI scripts fix problems first; when they fail, a person works a ticket, and a manual fix that can be automated becomes a new script')
    zone(d, 20, 540, 'Automated preventive support', TINT)
    zone(d, 576, 346, 'Manual preventive support', PANEL)
    d.el.append(f'<text x="{EX}" y="52" font-family="\'Inter\', sans-serif" font-size="15" font-weight="600" '
                f'letter-spacing="1.2" fill="{INK}">WHAT THE EMPLOYEE SEES</text>')

    # Automated
    step(d, 64, 'monitor_heart', 'Monitor laptops and servers', 'System, software, hardware', ('nexthink',))
    d.arrow((CX, 136), (CX, 147))
    diamond(d, 200, ['A failure,', 'or a risk of one?'], w=240, h=100)
    d.arrow((CX - 120, 200), (52, 200), (52, 100), (CX - BW / 2 - 4, 100))
    tag(d, 62, 190, 'No: keep watching')
    d.arrow((CX, 250), (CX, 273))
    tag(d, CX + 12, 268, 'Yes')
    step(d, 276, 'smart_toy', 'AI scripts fix it', 'Self-healing, on the laptop')
    sees(d, 312, CX + BW / 2, 'A problem found. We are fixing it.')
    d.arrow((CX, 348), (CX, 363))
    step(d, 366, 'manage_search', 'Check the status', 'Did the fix work?', ('nexthink',))
    d.arrow((CX, 438), (CX, 447))
    diamond(d, 492, ['Fixed?'], w=180, h=84)
    d.el.append(f'<path d="M{CX + 90} 492H{CX + BW / 2}" fill="none" stroke="{TEAL}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    sees(d, 492, CX + BW / 2, 'Fixed. You can carry on.')
    tag(d, CX + 100, 482, 'Yes')
    d.arrow((CX, 534), (CX, 621))
    tag(d, CX + 12, 556, 'No')

    # Manual
    step(d, 624, 'confirmation_number', 'A person analyses', 'A ticket opens, with the laptop data', ('now', 'nexthink'))
    sees(d, 660, CX + BW / 2, 'We are on it. Ticket INC12334.')
    d.arrow((CX, 696), (CX, 711))
    step(d, 714, 'check_circle', 'Ticket resolved', 'Status updates along the way', ('now',))
    sees(d, 750, CX + BW / 2, 'Fixed. Thanks for waiting.')
    d.arrow((CX, 786), (CX, 799))
    diamond(d, 852, ['Can the fix', 'be automated?'], w=240, h=100)
    d.arrow((CX - 120, 852), (34, 852), (34, 312), (CX - BW / 2 - 4, 312))
    tag(d, 44, 842, 'Yes: a new script')
    d.arrow((CX + 120, 852), (530, 852))
    tag(d, CX + 132, 842, 'No')
    d.rect(534, 830, 110, 44, '#fff', HAIR, rx=0, sw=1)
    d.t(589, 858, 'Manual', 17, 600, anchor='middle', fill=SECOND)

    # How messages reach people
    y = 800
    d.logo('nexthink', EX, y, 30)
    d.logo('avaamo', EX + 38, y, 30)
    d.lines(EX, y + 58, 'Messages reach the desktop and the phone. Some fixes ask first, like a new version or a disk clean-up.', 390, 16, 400, INK, lh=23)
    d.H = H
    return d
