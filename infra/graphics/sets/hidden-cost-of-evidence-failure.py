"""Evidence by Design Paper 02 graphics (insights/the-hidden-cost-of-evidence-failure.md).

Four of the paper's six figures, redrawn from the public working paper
(version 1.0) with its own labels:
  2. Two forms of irreversibility
  3. How evidence debt accumulates or is reduced
  4. Assessing the economic value lost
  5. Expected net value of alternative evidence strategies (hypothetical)
Figures 1 and 6 are HTML editorial sequences (ol.pa-steps) on the page.

Colour has one meaning throughout: navy for the main line and text, teal for
evidence that is generated or recovered, gold for the point to look at (the
window closing, costs falling elsewhere, the value lost, the sensitivity
scenarios). Dashed lines are what is not observed, not counted or not paid
for. Figure 5 uses the paper's hypothetical worked example; nothing else
shows data, and nothing here is an empirical finding.
"""
import os

from PIL import ImageFont

from pwa_style import *  # noqa: F401,F403  colours, font and drawing helpers

DESIGN_SYSTEM = '1.2'   # drawn with the v1.2 label floors (13px on screen)

INSIGHTS = os.path.join(ROOT, 'assets', 'images', 'insights')

# Arial metrics, via the metric-compatible Liberation Sans, so labels wrap to fit
_FONTS = '/usr/share/fonts/truetype/liberation/'
_cache = {}


def width(s, size, bold=False):
    key = (size, bold)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(_FONTS + ('LiberationSans-Bold.ttf' if bold else 'LiberationSans-Regular.ttf'), size)
    return _cache[key].getlength(s)


def wrap(s, w, size, bold=False):
    out, line = [], ''
    for word in s.split():
        trial = f'{line} {word}'.strip()
        if line and width(trial, size, bold) > w:
            out.append(line)
            line = word
        else:
            line = trial
    out.append(line)
    return out


def block(x, y, s, w, size=13, fill=MUTED, step=None, weight=None, anchor='start'):
    """Wrapped text; returns (markup, y of the last baseline)."""
    step = step or round(size * 1.3)
    lines = wrap(s, w, size, weight == 'bold')
    return [T(x, y + step * j, ln, size, fill, anchor, weight) for j, ln in enumerate(lines)], y + step * (len(lines) - 1)


def vsub(x, y, name, size, fill=NAVY, anchor='start'):
    """V with a subscript, as in the paper's equation."""
    an = '' if anchor == 'start' else f' text-anchor="{anchor}"'
    sub = max(size - 4, 12)
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="bold" fill="{fill}"{an}>V'
            f'<tspan font-size="{sub}" dy="{round(size * 0.3)}">{esc(name)}</tspan></text>')


def equation(x, y, size, anchor='middle'):
    sub = max(size - 4, 12)
    dy = round(size * 0.3)
    an = '' if anchor == 'start' else f' text-anchor="{anchor}"'
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="bold" fill="{NAVY}"{an}>L = V'
            f'<tspan font-size="{sub}" dy="{dy}">earlier</tspan><tspan dx="{round(size * 0.35)}" dy="-{dy}">− V</tspan>'
            f'<tspan font-size="{sub}" dy="{dy}">inherited</tspan></text>')


def vtext(x, y, s, size=13, fill=MUTED):
    """Text turned to run up the page (a vertical axis title)."""
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="middle" '
            f'transform="rotate(-90 {x:g} {y:g})">{esc(s)}</text>')


def diamond(x, y, r=7, fill=GOLD):
    return (f'<path d="M{x:g} {y - r:g} L{x + r:g} {y:g} L{x:g} {y + r:g} L{x - r:g} {y:g} Z" '
            f'fill="{fill}" stroke="{WHITE}" stroke-width="1.5"/>')


# ============================================================ 2. two forms of irreversibility
F2_TITLE = ('Two forms of irreversibility. A, evidence: the observation window. While the window is open, baseline, '
            'outcomes and resources used can be recorded as care happens, from before delivery (baseline '
            'circumstances) through service delivery (care, outcomes, resource use). The window closes when the cohort '
            'disperses and the care model changes. Once it is closed, recorded observations can be retrieved; others '
            'can only be estimated. At the later evaluation the gap is inherited: a later evaluation cannot recreate a '
            'missing observation. B, decision: the cost of reversing it rises over time as contracts are let, staff '
            'are recruited and the service is embedded.')

STAGES = [('Before delivery', 'Baseline circumstances'), ('Service delivery', 'Care, outcomes, resource use'),
          ('Cohort disperses', 'Care model changes'), ('Later evaluation', 'Gap is inherited')]
OPEN_TXT = 'Baseline, outcomes and resources used can be recorded as care happens'
CLOSED_TXT = 'Recorded observations can be retrieved; others can only be estimated'
LATER_TXT = 'A later evaluation cannot recreate a missing observation.'
STEPS = ['Contracts let', 'Staff recruited', 'Service embedded']


def irreversibility():
    d = [T(12, 24, 'A. Evidence: the observation window', 14, NAVY, weight='bold')]
    xs = [20, 222, 424, 596]
    TL = 172          # the timeline
    d.append(R(12, 58, xs[2] - 12, 88, PANEL))
    d.append(T(24, 80, 'Window open', 13, TEAL_D, weight='bold'))
    t, _ = block(24, 99, OPEN_TXT, xs[2] - 48, 13, MUTED, 17)
    d += t
    d.append(T(xs[2] + 12, 80, 'Window closed', 13, MUTED, weight='bold'))
    t, _ = block(xs[2] + 12, 99, CLOSED_TXT, xs[3] - xs[2] - 22, 13, MUTED, 17)
    d += t
    t, _ = block(xs[3] + 12, 80, LATER_TXT, 708 - xs[3] - 12, 13, NAVY, 17)
    d += t
    d += [T(xs[2], 46, 'Window closes', 13, GOLD_T, 'middle', 'bold'),
          L(xs[2], 52, xs[2], TL - 8, GOLD, 1.5, '4 4'),
          L(xs[0], TL, xs[2], TL, NAVY, 2), L(xs[2], TL, xs[3], TL, MUTED, 1.5, '5 5')]
    d += [dot(xs[0], TL), dot(xs[1], TL), focus(xs[2], TL), dot(xs[3], TL, MUTED)]
    for (name, sub), x in zip(STAGES, xs):
        d += [T(x - 4.5, TL + 26, name, 13, NAVY, weight='bold'), T(x - 4.5, TL + 44, sub, 12, MUTED)]
    d.append(L(12, 246, 708, 246))

    # B: a step line, cost of reversal against time
    d.append(T(12, 276, 'B. Decision: the cost of reversing it', 14, NAVY, weight='bold'))
    X0, Y0, X1, YT = 56, 404, 640, 300
    d += [L(X0, YT, X0, Y0, MUTED, 1), L(X0, Y0, X1, Y0, MUTED, 1),
          vtext(36, (YT + Y0) / 2, 'Cost of reversal', 13), T((X0 + X1) / 2, Y0 + 24, 'Time', 13, MUTED, 'middle')]
    lv = [392, 352, 314]
    sx = [72, 240, 424]
    path = f'M{X0 + 4} {lv[0]} L{sx[1]} {lv[0]} L{sx[1]} {lv[1]} L{sx[2]} {lv[1]} L{sx[2]} {lv[2]} L{X1} {lv[2]}'
    d.append(P(path, NAVY, 2))
    for i, s in enumerate(STEPS):
        d += [dot(sx[i], lv[i], TEAL), T(sx[i] + 10, lv[i] - 10, s, 13, NAVY)]
    desk = svg(720, 440, F2_TITLE, d)

    # phone: the window and its stages run down the page, then the step line
    m = [T(6, 22, 'A. Evidence: the observation window', 15, NAVY, weight='bold')]
    X, TX, W = 18, 38, 314
    y = 52
    band_top = y - 18
    m.append(T(TX, y, 'Window open', 13, TEAL_D, weight='bold'))
    t, y = block(TX, y + 19, OPEN_TXT, W, 13, MUTED, 17)
    m += t
    y += 34
    ys = []
    for name, sub in STAGES[:2]:
        ys.append(y)
        m += [T(TX, y + 5, name, 13, NAVY, weight='bold'), T(TX, y + 23, sub, 13, MUTED)]
        y += 52
    band_bottom = y - 14
    m.insert(1, R(0, band_top, 360, band_bottom - band_top, PANEL))
    y += 10
    m += [L(0, band_bottom + 8, 360, band_bottom + 8, GOLD, 1.5, '4 4'),
          T(354, band_bottom + 26, 'Window closes', 13, GOLD_T, 'end', 'bold')]
    y += 18
    ys.append(y)
    m += [T(TX, y + 5, STAGES[2][0], 13, NAVY, weight='bold'), T(TX, y + 23, STAGES[2][1], 13, MUTED)]
    y += 56
    m.append(T(TX, y, 'Window closed', 13, MUTED, weight='bold'))
    t, y = block(TX, y + 19, CLOSED_TXT, W, 13, MUTED, 17)
    m += t
    y += 34
    ys.append(y)
    m += [T(TX, y + 5, STAGES[3][0], 13, NAVY, weight='bold'), T(TX, y + 23, STAGES[3][1], 13, MUTED)]
    t, y = block(TX, y + 47, LATER_TXT, W, 13, NAVY, 17)
    m += t
    m += [L(X, ys[0], X, ys[2], NAVY, 2), L(X, ys[2], X, ys[3], MUTED, 1.5, '5 5'),
          dot(X, ys[0]), dot(X, ys[1]), focus(X, ys[2]), dot(X, ys[3], MUTED)]
    y += 30
    m.append(L(6, y, 354, y))
    y += 30
    m.append(T(6, y, 'B. Decision: the cost of reversing it', 15, NAVY, weight='bold'))
    YT, Y0 = y + 30, y + 166
    X0, X1 = 34, 354
    m += [L(X0, YT, X0, Y0, MUTED, 1), L(X0, Y0, X1, Y0, MUTED, 1),
          vtext(20, (YT + Y0) / 2, 'Cost of reversal', 13), T((X0 + X1) / 2, Y0 + 24, 'Time', 13, MUTED, 'middle')]
    lv = [Y0 - 14, Y0 - 58, Y0 - 102]
    sx = [46, 136, 226]
    m.append(P(f'M{X0 + 4} {lv[0]} L{sx[1]} {lv[0]} L{sx[1]} {lv[1]} L{sx[2]} {lv[1]} L{sx[2]} {lv[2]} L{X1} {lv[2]}', NAVY, 2))
    for i, s in enumerate(STEPS):
        m += [dot(sx[i], lv[i], TEAL), T(sx[i] + 8, lv[i] - 10, s, 13, NAVY)]
    return desk, svg(360, Y0 + 40, F2_TITLE, m)


# ============================================================ 3. how evidence debt accumulates
F3_TITLE = ('How evidence debt accumulates or is reduced. A, transmission between organisations: an original investment '
            '(measurement, delivery and evidence choices) is followed by a subsequent evaluation (recovery, appraisal, '
            'synthesis or new analysis) and a later decision (adoption, adaptation or withdrawal). After the subsequent '
            'evaluation, debt is either reduced or retired (evidence recovered; a question resolved, reframed or no '
            'longer material) or persists or grows (constraints unresolved, extra work, or new evidence needs '
            'identified). B, where the costs fall: the measurement decision, whether to record baseline, outcome and '
            'resource data, is where any saving falls. Costs and consequences can fall elsewhere (wrong pockets): on '
            'later evaluators (reconstruction, reconciliation and rework), delivery staff (repeated requests for data '
            'they cannot easily supply), specialist suppliers (unpriced work beyond the contracted scope), '
            'commissioners (decisions delayed, or taken on weaker evidence) and patients (delayed access, or continued '
            'use of a weaker service).')

CHAIN = [('Original investment', 'Measurement, delivery and evidence choices.'),
         ('Subsequent evaluation', 'Recovery, appraisal, synthesis or new analysis.'),
         ('Later decision', 'Adoption, adaptation or withdrawal.')]
OUTCOMES = [('Debt reduced or retired', 'Evidence recovered; a question resolved, reframed or no longer material.', TEAL, TEAL_D),
            ('Debt persists or grows', 'Constraints unresolved, extra work, or new evidence needs identified.', GOLD, GOLD_T)]
BEARERS = [('Later evaluators', 'Reconstruction, reconciliation and rework'),
           ('Delivery staff', 'Repeated requests for data they cannot easily supply'),
           ('Specialist suppliers', 'Unpriced work beyond the contracted scope'),
           ('Commissioners', 'Decisions delayed, or taken on weaker evidence'),
           ('Patients', 'Delayed access, or continued use of a weaker service')]
MEASURE_TXT = 'Whether to record baseline, outcome and resource data.'


def accumulation():
    d = [T(12, 24, 'A. Transmission between organisations', 14, NAVY, weight='bold')]
    xs, LY = [20, 262, 504], 58
    d.append(L(xs[0], LY, 700, LY, NAVY, 2))
    for i, (name, txt) in enumerate(CHAIN):
        d += [dot(xs[i], LY), T(xs[i] - 4.5, LY + 26, name, 13, NAVY, weight='bold')]
        t, _ = block(xs[i] - 4.5, LY + 45, txt, 206, 13, MUTED, 17)
        d += t
        if i:
            d.append(arrow(xs[i] - 12, LY, 0, NAVY, 2, 7))
    # the subsequent evaluation leads to one of two outcomes
    BY = 140
    d += [L(xs[1], LY + 76, xs[1], BY, MUTED, 1.25), L(20, BY, 412, BY, MUTED, 1.25),
          L(20, BY, 20, BY + 12, MUTED, 1.25), L(412, BY, 412, BY + 12, MUTED, 1.25)]
    for x, (name, txt, col, tcol) in zip((20, 412), OUTCOMES):
        d += [L(x, BY + 20, x + 280, BY + 20, col, 2.5), T(x, BY + 42, name, 13, tcol, weight='bold')]
        t, _ = block(x, BY + 61, txt, 288, 13, MUTED, 17)
        d += t
    d.append(L(12, 246, 708, 246))

    # B: the saving falls in one budget, the costs elsewhere (dashed: not counted where the saving is made)
    d.append(T(12, 276, 'B. Where the costs fall', 14, NAVY, weight='bold'))
    d.append(T(12, 312, 'Measurement decision', 13, NAVY, weight='bold'))
    t, yb = block(12, 331, MEASURE_TXT, 190, 13, MUTED, 17)
    d += t
    d.append(T(12, yb + 26, 'Any saving falls in this budget.', 13, TEAL_D, weight='bold'))
    ty = [306, 352, 398, 444, 490]
    SX, BX, TX = 214, 360, 384
    my = ty[2]
    d += [dot(SX, my), L(SX, my, BX, my, GOLD, 1.75, '5 4'), L(BX, ty[0], BX, ty[-1], GOLD, 1.75, '5 4')]
    d += [T(232, my - 46, 'Costs and', 13, GOLD_T, weight='bold'),
          T(232, my - 29, 'consequences can', 13, GOLD_T, weight='bold'),
          T(232, my - 12, 'fall elsewhere', 13, GOLD_T, weight='bold'),
          T(232, my + 22, '(wrong pockets)', 13, MUTED)]
    for y, (name, txt) in zip(ty, BEARERS):
        d += [L(BX, y, TX - 6, y, GOLD, 1.75, '5 4'), dot(TX, y, NAVY, 4),
              T(TX + 14, y - 3, name, 13, NAVY, weight='bold'), T(TX + 14, y + 14, txt, 13, MUTED)]
    desk = svg(720, 516, F3_TITLE, d)

    # phone
    m = [T(6, 22, 'A. Transmission between organisations', 15, NAVY, weight='bold')]
    X, TX, W = 18, 38, 314
    y, ys = 56, []
    for name, txt in CHAIN:
        ys.append(y)
        m.append(T(TX, y + 5, name, 13, NAVY, weight='bold'))
        t, y = block(TX, y + 24, txt, W, 13, MUTED, 17)
        m += t
        y += 36
    m.append(L(X, ys[0], X, ys[-1], NAVY, 2))
    m += [dot(X, yy) for yy in ys]
    y += 4
    m.append(T(6, y, 'After the subsequent evaluation:', 13, MUTED))
    y += 30
    for name, txt, col, tcol in OUTCOMES:
        m += [L(6, y - 18, 160, y - 18, col, 2.5), T(6, y, name, 13, tcol, weight='bold')]
        t, y = block(6, y + 19, txt, 340, 13, MUTED, 17)
        m += t
        y += 44
    m.append(L(6, y - 14, 354, y - 14))
    y += 16
    m.append(T(6, y, 'B. Where the costs fall', 15, NAVY, weight='bold'))
    y += 34
    m.append(T(6, y, 'Measurement decision', 13, NAVY, weight='bold'))
    t, y = block(6, y + 19, MEASURE_TXT, 340, 13, MUTED, 17)
    m += t
    m.append(T(6, y + 24, 'Any saving falls in this budget.', 13, TEAL_D, weight='bold'))
    y += 64
    m += [T(6, y, 'Costs and consequences can fall elsewhere', 13, GOLD_T, weight='bold'),
          T(6, y + 18, '(wrong pockets)', 13, MUTED)]
    y += 50
    top = y
    for name, txt in BEARERS:
        m += [dot(TX - 6, y - 4, NAVY, 4), T(TX + 6, y, name, 13, NAVY, weight='bold')]
        t, y = block(TX + 6, y + 18, txt, 300, 13, MUTED, 17)
        m += t
        y += 34
    m.insert(-1, L(X - 6, top - 30, X - 6, y - 38, GOLD, 1.75, '5 4'))
    return desk, svg(360, y - 10, F3_TITLE, m)


# ============================================================ 4. assessing the economic value lost
F4_TITLE = ('Assessing the economic value lost. From a common starting point (the same information, population, '
            'perspective and horizon), two paths: a feasible earlier evidence strategy, which generates information '
            'while it can still be collected so that later actions respond to it, with expected net value V earlier '
            'including the cost of measurement; and a path with an inherited shortfall, where early choices constrain '
            'later options and the best feasible later response is taken, with expected net value V inherited '
            'including later recovery or research costs. L equals V earlier minus V inherited: a positive value is the '
            'expected value lost relative to that alternative.')

PATHS = [('Feasible earlier evidence strategy', 'Generate information while it can still be collected. Later actions respond to it.',
          'earlier', 'Expected net value, including the cost of measurement.', NAVY, NAVY, None),
         ('Path with inherited shortfall', 'Early choices constrain later options. The best feasible later response is taken.',
          'inherited', 'Expected net value, including later recovery or research costs.', TEAL, TEAL_D, '6 5')]


def value_lost():
    d = [T(360, 24, 'Common starting point', 14, NAVY, 'middle', 'bold'),
         T(360, 43, 'Same information, population, perspective and horizon', 13, MUTED, 'middle'),
         dot(360, 62)]
    cols = [(40, 196), (392, 548)]
    for (x, cx), (name, txt, vname, vtxt, col, tcol, dash) in zip(cols, PATHS):
        d.append(P(f'M360 62 C360 86 {cx} 80 {cx} 104', col, 2, dash))
        d += [L(x, 112, x + 288, 112, col, 2.5, dash), T(x, 136, name, 13, tcol, weight='bold')]
        t, yb = block(x, 155, txt, 288, 13, MUTED, 17)
        d += t
        d += [L(cx, yb + 14, cx, 214, col, 1.5, dash), dot(cx, 220, col, 4)]
        d.append(vsub(x, 250, vname, 18, NAVY))
        t, yb = block(x, 272, vtxt, 288, 13, MUTED, 17)
        d += t
    d += [P('M196 300 C196 330 360 318 360 344', NAVY, 1.5), P('M548 300 C548 330 360 318 360 344', TEAL, 1.5, '6 5'),
          focus(360, 350), equation(360, 384, 18),
          T(360, 406, 'A positive value is the expected value lost relative to that alternative', 13, MUTED, 'middle')]
    desk = svg(720, 424, F4_TITLE, d)

    m = [T(6, 22, 'Common starting point', 15, NAVY, weight='bold'),
         T(6, 41, 'Same information, population,', 13, MUTED), T(6, 58, 'perspective and horizon', 13, MUTED)]
    y = 98
    X, TX, W = 18, 38, 314
    for name, txt, vname, vtxt, col, tcol, dash in PATHS:
        top = y
        m += [T(TX, y, name, 13, tcol, weight='bold')]
        t, y = block(TX, y + 19, txt, W, 13, MUTED, 17)
        m += t
        m.append(vsub(TX, y + 40, vname, 17, NAVY))
        t, y = block(TX, y + 62, vtxt, W, 13, MUTED, 17)
        m += t
        m += [L(X, top - 18, X, y + 4, col, 2.5, dash), dot(X, top - 18, col, 4)]
        y += 52
    m += [focus(X, y - 6), equation(TX, y, 17, 'start')]
    t, y = block(TX, y + 24, 'A positive value is the expected value lost relative to that alternative', W, 13, MUTED, 17)
    m += t
    return desk, svg(360, y + 18, F4_TITLE, m)


# ============================================================ 5. expected net value of the strategies
F5_TITLE = ('Expected net value of alternative evidence strategies, hypothetical, relative to deciding now not to adopt, '
            'in thousands of pounds. Decide now, do not adopt: 0 (base case). Further modelling of existing evidence: '
            'minus 12.0. Targeted comparative study, defer adoption: plus 42.8, the deferred study benchmark. Adopt with '
            'prospective comparative research: plus 59.6. Two one-way sensitivity scenarios for adoption with '
            'research: weaker research signal, plus 2.0; reversal cost 40 thousand pounds, plus 41.0.')

ROWS = [(['Decide now:', 'do not adopt'], 0.0), (['Further modelling of', 'existing evidence'], -12.0),
        (['Targeted comparative study;', 'defer adoption'], 42.8), (['Adopt with prospective', 'comparative research'], 59.6)]
SENS = [('Weaker research signal: +2.0', 2.0), ('Reversal cost £40k: +41.0', 41.0)]
AXIS_T = 'Expected net value relative to deciding now not to adopt (£000)'
BENCH = 'Deferred study benchmark: +42.8'


def fmt(v, dp=1):
    if v == 0:
        return '0'
    return f'+{v:.{dp}f}' if v > 0 else f'\u2212{abs(v):.{dp}f}'


def strategies():
    X0, X1, LO, HI = 236, 692, -20, 70
    sx = lambda v: X0 + (v - LO) * (X1 - X0) / (HI - LO)  # noqa: E731
    TOP, ROW, BAR = 52, 74, 28
    AX = TOP + ROW * 4 + 46
    d = []
    for k in range(LO, HI + 1, 10):
        d += [L(sx(k), TOP - 10, sx(k), AX, LINE, 1), T(sx(k), AX + 20, fmt(k, 0), 13, MUTED, 'middle')]
    d += [L(X0, AX, X1, AX, MUTED, 1), L(sx(0), TOP - 10, sx(0), AX, NAVY, 1.5),
          T((X0 + X1) / 2, AX + 44, AXIS_T, 13, MUTED, 'middle'),
          L(sx(42.8), 30, sx(42.8), AX, TEAL, 1.5, '5 4'), T(sx(42.8), 22, BENCH, 13, TEAL_D, 'middle')]
    for i, (lab, v) in enumerate(ROWS):
        cy = TOP + ROW * i + ROW / 2 - 10
        d += [T(X0 - 14, cy - 3, lab[0], 13, NAVY, 'end'), T(X0 - 14, cy + 14, lab[1], 13, NAVY, 'end')]
        if v == 0:
            d += [T(sx(0) + 8, cy - 2, '0', 13, NAVY, weight='bold'), T(sx(0) + 8, cy + 15, '(base case)', 13, MUTED)]
            continue
        x0, x1 = sorted((sx(0), sx(v)))
        d.append(R(x0, cy - BAR / 2, x1 - x0, BAR, MUTED if v < 0 else NAVY))
        if v < 0:
            d.append(T(x0 - 8, cy + 5, fmt(v), 13, NAVY, 'end', 'bold'))
        else:
            d.append(T(x1 + 8, cy + 5, fmt(v), 13, NAVY, weight='bold'))
        if i == 3:
            for j, (s, sv) in enumerate(SENS):
                ly = cy + BAR / 2 + 22 + 18 * (1 - j)   # the further label sits higher, so leaders do not cross
                d += [L(sx(sv), cy + 7, sx(sv) + (14 if j == 0 else -10), ly - 13, GOLD, 1),
                      diamond(sx(sv), cy),
                      T(sx(sv) + (18 if j == 0 else -14), ly, s, 13, GOLD_T, 'start' if j == 0 else 'end')]
    desk = svg(720, AX + 60, F5_TITLE, d)

    # phone: row labels above each bar; axis labelled every 20
    X0, X1 = 30, 340
    sx = lambda v: X0 + (v - LO) * (X1 - X0) / (HI - LO)  # noqa: E731
    m = [T(sx(42.8), 18, 'Deferred study', 13, TEAL_D, 'end'), T(sx(42.8), 35, 'benchmark: +42.8', 13, TEAL_D, 'end')]
    y = 72
    tops = y - 26
    for i, (lab, v) in enumerate(ROWS):
        m += [R(0, y - 17, 360, 24, WHITE), T(6, y, ' '.join(lab), 13, NAVY, weight='bold')]
        cy = y + 26
        if v == 0:
            m += [T(sx(0) + 8, cy + 5, '0 (base case)', 13, MUTED)]
        else:
            x0, x1 = sorted((sx(0), sx(v)))
            m.append(R(x0, cy - 12, x1 - x0, 24, MUTED if v < 0 else NAVY))
            m.append(T(x0 - 6, cy + 5, fmt(v), 13, NAVY, 'end', 'bold') if v < 0 else T(x1 + 6, cy + 5, fmt(v), 13, NAVY, weight='bold'))
        if i == 3:
            for j, (s, sv) in enumerate(SENS):
                m.append(diamond(sx(sv), cy, 6))
            m += [R(0, cy + 22, 360, 44, WHITE),
                  diamond(13, cy + 35, 6), T(26, cy + 40, SENS[0][0], 13, GOLD_T),
                  diamond(13, cy + 55, 6), T(26, cy + 60, SENS[1][0], 13, GOLD_T)]
            y = cy + 70
        else:
            y = cy + 50
    AX = y + 6
    m = [L(sx(0), tops, sx(0), AX, NAVY, 1.5), L(sx(42.8), 42, sx(42.8), AX, TEAL, 1.5, '5 4')] + m
    for k in range(LO, HI + 1, 10):
        m.insert(0, L(sx(k), tops, sx(k), AX, LINE, 1))
        if k % 20 == 0:
            m.append(T(sx(k), AX + 20, fmt(k, 0), 13, MUTED, 'middle'))
    m.append(L(X0, AX, X1, AX, MUTED, 1))
    t, yb = block(6, AX + 46, AXIS_T, 340, 13, MUTED, 17)
    m += t
    return desk, svg(360, yb + 16, F5_TITLE, m)


# ============================================================ opening graphic (unnumbered)
F0_TITLE = ('The value lost when evidence falls short. Two paths run from a common starting point. On the feasible '
            'earlier evidence strategy, information is generated while it can still be collected: measurement during '
            'delivery, recorded as care happens, then a later decision in which later actions respond to it. On the '
            'path with an inherited shortfall, the window closes, the gap is inherited (reconstruction, reconciliation '
            'and rework) and the later decision is delayed, or taken on weaker evidence. Each path ends at its expected '
            'net value, V earlier and V inherited. The gap between them is L, equal to V earlier minus V inherited: a '
            'positive value is the expected value lost relative to that alternative. Concept only.')


def gap_bracket(x, y1, y2, label_x, size=16):
    """The gold interval between the two paths' values, labelled L."""
    return [L(x, y1, x, y2, GOLD, 2.5), L(x - 7, y1, x + 7, y1, GOLD, 2.5), L(x - 7, y2, x + 7, y2, GOLD, 2.5),
            T(label_x, (y1 + y2) / 2 + size * 0.35, 'L', size, GOLD_T, weight='bold')]


def overview():
    # Arrangement agreed with the author: a stage on each path, the gap L on the right.
    # Every label is the paper's own wording (Figures 2, 3 and 4). L is signed in the
    # paper, so the ends are not labelled higher or lower.
    SX, WX, EX = 150, 300, 560
    UY, LY, MY = 92, 252, 172
    S1, S2 = 330, 460
    d = [T(136, MY - 4, 'Common', 13, NAVY, 'end', 'bold'), T(136, MY + 13, 'starting point', 13, NAVY, 'end', 'bold'),
         L(SX, UY, SX, LY, NAVY, 2.5), dot(SX, MY),
         L(SX, UY, EX, UY, NAVY, 2.5),
         L(SX, LY, WX, LY, NAVY, 2.5), L(WX, LY, EX, LY, TEAL, 2.2, '6 5'),
         L(WX, LY - 30, WX, LY + 64, MUTED, 1.2, '4 5'), T(WX, LY - 38, 'Window closes', 13, MUTED, 'middle'),
         dot(S1, UY), dot(S2, UY), dot(S1, LY, MUTED), dot(S2, LY, MUTED), dot(EX, UY), dot(EX, LY, TEAL)]
    d += [T(SX + 14, UY - 30, 'Feasible earlier evidence strategy', 13, NAVY, weight='bold'),
          T(SX + 14, UY - 13, 'Generate information while it can still be collected.', 13, MUTED)]
    t, _ = block(SX + 14, LY + 26, 'Path with inherited shortfall', 130, 13, TEAL_D, 17, 'bold')
    d += t
    stages = [(S1, UY, 'Measurement during delivery', 'Recorded as care happens'),
              (S2, UY, 'Later decision', 'Later actions respond to it'),
              (S1, LY, 'Gap is inherited', 'Reconstruction, reconciliation and rework'),
              (S2, LY, 'Later decision', 'Delayed, or taken on weaker evidence')]
    for x, y, h, sub in stages:
        t, yh = block(x - 4.5, y + 26, h, 118, 13, NAVY, 17, 'bold')
        d += t
        t, _ = block(x - 4.5, yh + 19, sub, 118, 13, MUTED, 17)
        d += t
    d += [vsub(EX + 14, UY + 6, 'earlier', 16), vsub(EX + 14, LY + 6, 'inherited', 16),
          L(626, UY, 640, UY, LINE, 1), L(626, LY, 640, LY, LINE, 1)]
    d += gap_bracket(648, UY, LY, 664, 18)
    d += [equation(360, 360, 16),
          T(360, 382, 'A positive value is the expected value lost relative to that alternative', 13, MUTED, 'middle')]
    desk = svg(720, 398, F0_TITLE, d)

    # phone: the two paths one after the other, each running down the page
    X, TX, W = 18, 38, 314
    m = [dot(X, 18), T(TX, 23, 'Common starting point', 13, NAVY, weight='bold')]
    y = 70
    m += [T(TX, y, 'Feasible earlier evidence strategy', 14, NAVY, weight='bold')]
    t, y = block(TX, y + 19, 'Generate information while it can still be collected.', W, 13, MUTED, 17)
    m += t
    y += 36
    top = y
    for h, sub in [('Measurement during delivery', 'Recorded as care happens'), ('Later decision', 'Later actions respond to it')]:
        m += [dot(X, y - 4), T(TX, y, h, 13, NAVY, weight='bold'), T(TX, y + 18, sub, 13, MUTED)]
        y += 50
    m += [dot(X, y - 4), vsub(TX, y + 2, 'earlier', 16)]
    m.insert(0, L(X, 18, X, y - 4, NAVY, 2.5))
    y += 44
    m += [T(TX, y, 'Path with inherited shortfall', 14, TEAL_D, weight='bold')]
    y += 34
    t0 = y
    m += [L(0, y - 4, 360, y - 4, MUTED, 1.2, '4 5'), T(354, y - 12, 'Window closes', 13, MUTED, 'end')]
    y += 26
    for h, sub in [('Gap is inherited', 'Reconstruction, reconciliation and rework'), ('Later decision', 'Delayed, or taken on weaker evidence')]:
        m += [dot(X, y - 4, MUTED), T(TX, y, h, 13, NAVY, weight='bold')]
        t, y2 = block(TX, y + 18, sub, W, 13, MUTED, 17)
        m += t
        y = y2 + 32
    m += [dot(X, y - 4, TEAL), vsub(TX, y + 2, 'inherited', 16)]
    m.insert(0, L(X, t0 - 4, X, y - 4, TEAL, 2.2, '6 5'))
    y += 46
    m += [focus(X, y - 6), equation(TX, y, 16, 'start')]
    t, y = block(TX, y + 24, 'A positive value is the expected value lost relative to that alternative', W, 13, MUTED, 17)
    m += t
    return desk, svg(360, y + 18, F0_TITLE, m)

GRAPHICS = [
    (INSIGHTS, 'hcef-overview', overview),
    (INSIGHTS, 'hcef-fig2-irreversibility', irreversibility),
    (INSIGHTS, 'hcef-fig3-evidence-debt', accumulation),
    (INSIGHTS, 'hcef-fig4-value-lost', value_lost),
    (INSIGHTS, 'hcef-fig5-strategies', strategies),
]
