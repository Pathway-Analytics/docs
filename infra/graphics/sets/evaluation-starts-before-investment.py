"""Insights article graphics (insights/evaluation-starts-before-investment.md).

Two conceptual figures. Neither shows data. All wording is taken from the
article: the stage descriptions and outputs, the gate names, and the five
stages of the pathway-based evidence model.
"""
import os

from pwa_style import *  # noqa: F401,F403  colours, font and drawing helpers

DESIGN_SYSTEM = '1.2'   # drawn with the v1.2 label floors (13px on screen)

INSIGHTS = os.path.join(ROOT, 'assets', 'images', 'insights')

# ============================================================ 1. lifecycle
LC_TITLE = ('From investment to impact: seven stages and three decision gates. 1 Define: understand patient need, '
            'inequalities and the underlying system problem; output, an agreed problem statement. 2 Appraise: map '
            'existing pathways, assess alternatives and examine the investment case; output, an initial investment '
            'case. 3 Design: develop the intervention, implementation model and evaluation together; output, an '
            'intervention design and evaluation framework. Gate 1, before award. 4 Embed: agree evidence '
            'requirements, datasets, resource reporting and governance; output, operational and evidence readiness. '
            'Gate 2, before launch. 5 Learn and adapt: review delivery, quality, costs and emerging findings with '
            'partners; output, documented learning and adaptations. 6 Evaluate: assess outcomes, additionality, '
            'equity and value for money; output, independent evaluation findings. Gate 3, before scale. 7 Decide: '
            'assess affordability, sustainability and the case for further investment; output, a decision to '
            'continue, adapt, scale or withdraw. Learning may lead back to earlier stages. Patient involvement, '
            'partnership working, economic analysis, independent challenge and digital infrastructure run '
            'throughout.')

# (name lines, description lines, output lines) wrapped for the 85-unit desktop columns
STAGES = [
    (['Define'], ['Understand', 'patient need,', 'inequalities', 'and the', 'underlying', 'system', 'problem.'],
     ['An agreed', 'problem', 'statement']),
    (['Appraise'], ['Map existing', 'pathways,', 'assess', 'alternatives', 'and examine', 'the investment', 'case.'],
     ['An initial', 'investment', 'case']),
    (['Design'], ['Develop the', 'intervention,', 'implementation', 'model and', 'evaluation', 'together.'],
     ['An intervention', 'design and', 'evaluation', 'framework']),
    (['Embed'], ['Agree', 'evidence', 'requirements,', 'datasets,', 'resource', 'reporting and', 'governance.'],
     ['Operational', 'and evidence', 'readiness']),
    (['Learn and', 'adapt'], ['Review', 'delivery,', 'quality, costs', 'and emerging', 'findings with', 'partners.'],
     ['Documented', 'learning and', 'adaptations']),
    (['Evaluate'], ['Assess', 'outcomes,', 'additionality,', 'equity and', 'value for', 'money.'],
     ['Independent', 'evaluation', 'findings']),
    (['Decide'], ['Assess', 'affordability,', 'sustainability', 'and the case', 'for further', 'investment.'],
     ['A decision to', 'continue,', 'adapt, scale or', 'withdraw']),
]
# phone wording: the same text, wrapped for one 290-unit column
PHONE_STAGES = [
    ('Define', ['Understand patient need, inequalities and the', 'underlying system problem.'],
     ['an agreed problem statement']),
    ('Appraise', ['Map existing pathways, assess alternatives and', 'examine the investment case.'],
     ['an initial investment case']),
    ('Design', ['Develop the intervention, implementation model', 'and evaluation together.'],
     ['an intervention design and evaluation', 'framework']),
    ('Embed', ['Agree evidence requirements, datasets, resource', 'reporting and governance.'],
     ['operational and evidence readiness']),
    ('Learn and adapt', ['Review delivery, quality, costs and emerging', 'findings with partners.'],
     ['documented learning and adaptations']),
    ('Evaluate', ['Assess outcomes, additionality, equity and value', 'for money.'],
     ['independent evaluation findings']),
    ('Decide', ['Assess affordability, sustainability and the case for', 'further investment.'],
     ['a decision to continue, adapt, scale or', 'withdraw']),
]
GATES = {2: ('Gate 1', 'Before award'), 3: ('Gate 2', 'Before launch'), 5: ('Gate 3', 'Before scale')}
FOUNDATIONS = ['Patient involvement', 'Partnership working', 'Economic analysis', 'Independent challenge',
               'Digital infrastructure']
FOUND_W = [105, 106, 99, 121, 107]   # widths at 12 units, Arial metrics
LOOP_LABEL = 'Learning may lead back to earlier stages'


def lifecycle():
    # desktop: one straight line through seven stages; each gate is a gold rule between two stages
    W, w, g, G = 720, 85, 12, 22
    xs, x = [], 12
    for i in range(7):
        xs.append(x)
        x += w + (G if i in GATES else g)
    gate_x = {i: xs[i] + w + G / 2 for i in GATES}
    Y, NAME, DESC, OUT_L = 70, 96, 134, 250
    BOTTOM = 318
    d = []
    for i, (gname, when) in GATES.items():
        gx = gate_x[i]
        d += [T(gx, 24, gname, 13, GOLD_T, 'middle', 'bold'), T(gx, 40, when, 12, GOLD_T, 'middle'),
              L(gx, 48, gx, BOTTOM, GOLD, 1.75)]
    d += [L(12, Y, 702, Y, NAVY, 1.75), arrow(708, Y, 0, NAVY)]
    for i, (x, (names, desc, out)) in enumerate(zip(xs, STAGES)):
        d.append(dot(x + 4.5, Y, NAVY, 4.5))
        d.append(T(x, NAME, str(i + 1), 13, TEAL_D, weight='bold'))
        d += [T(x + 12, NAME + 16 * j, s, 13, NAVY, weight='bold') for j, s in enumerate(names)]
        d += [T(x, DESC + 15 * j, s, 12, MUTED) for j, s in enumerate(desc)]
        d.append(T(x, OUT_L, 'Output', 12, NAVY, weight='bold'))
        d += [T(x, OUT_L + 16 + 15 * j, s, 12, NAVY) for j, s in enumerate(out)]
    # iteration: learning during implementation may lead back to the start
    lx, rx, ly = xs[0] + 4.5, xs[4] + 4.5, 340
    d += [P(f'M{rx:g} {BOTTOM + 6} L{rx:g} {ly} L{lx:g} {ly} L{lx:g} {BOTTOM + 10}', TEAL, 1.5, '4 4'),
          arrow(lx, BOTTOM + 6, -90, TEAL, 1.5, 7),
          T((lx + rx) / 2, ly + 20, LOOP_LABEL, 12, TEAL_D, 'middle')]
    # cross-cutting foundations
    d += [L(12, 378, 708, 378), T(12, 402, 'Running throughout', 12, MUTED, weight='bold')]
    x = 12
    for s, sw in zip(FOUNDATIONS, FOUND_W):
        d += [dot(x + 4.5, 419.5, TEAL, 4.5), T(x + 14, 424, s, 12, NAVY)]
        x += 14 + sw + 18
    desk = svg(W, 440, LC_TITLE, d)

    # phone: the line runs down the left; gates cross it as gold rules
    X, TX = 18, 38
    m, y, dots = [], 8, []
    stage_y = {}
    for i, (name, desc, out) in enumerate(PHONE_STAGES):
        stage_y[i] = y + 11
        dots.append(y + 11)
        m += [T(TX, y + 16, f'{i + 1}', 15, TEAL_D, weight='bold'), T(TX + 16, y + 16, name, 15, NAVY, weight='bold')]
        yy = y + 36
        for s in desc:
            m.append(T(TX, yy, s, 13, MUTED))
            yy += 17
        for j, s in enumerate(out):
            if j == 0:
                m.append(f'<text x="{TX}" y="{yy:g}" font-size="13" fill="{NAVY}"><tspan font-weight="bold">Output:</tspan> {esc(s)}</text>')
            else:
                m.append(T(TX, yy, s, 13, NAVY))
            yy += 17
        y = yy + 10
        if i in GATES:
            gname, when = GATES[i]
            m += [L(6, y + 4, 330, y + 4, GOLD, 1.75),
                  T(TX, y + 24, f'{gname}: {when.lower()}', 13, GOLD_T, weight='bold')]
            y += 44
    end = y - 4
    m = [L(X, stage_y[0], X, end, NAVY, 1.75), arrow(X, end + 6, 90, NAVY)] + [dot(X, cy, NAVY, 5) for cy in dots] + m
    # iteration, drawn down the right-hand edge
    RX = 346
    m += [P(f'M330 {stage_y[4]:g} L{RX} {stage_y[4]:g} L{RX} {stage_y[0]:g} L334 {stage_y[0]:g}', TEAL, 1.5, '4 4'),
          arrow(330, stage_y[0], 180, TEAL, 1.5, 7)]
    y = end + 30
    m += [P(f'M8 {y - 4} L30 {y - 4}', TEAL, 1.5, '4 4'), T(TX, y, LOOP_LABEL, 13, TEAL_D)]
    y += 26
    m += [L(6, y, 354, y), T(6, y + 24, 'Running throughout', 13, MUTED, weight='bold')]
    y += 24
    for s in FOUNDATIONS:
        y += 22
        m += [dot(X, y - 4.5, TEAL, 4.5), T(TX, y, s, 13, NAVY)]
    return desk, svg(360, y + 14, LC_TITLE, m)


# ============================================================ 2. evidence model
EM_TITLE = ('A pathway-based evidence model in five stages. Reach: unique people and priority populations. Engage: '
            'assessment and eligibility. Link: referral and attendance. Treat: treatment initiation and continuity. '
            'Outcome: health, access and equity.')
EVIDENCE = [('Reach', ['Unique people and', 'priority populations'], 'Unique people and priority populations'),
            ('Engage', ['Assessment and', 'eligibility'], 'Assessment and eligibility'),
            ('Link', ['Referral and', 'attendance'], 'Referral and attendance'),
            ('Treat', ['Treatment initiation', 'and continuity'], 'Treatment initiation and continuity'),
            ('Outcome', ['Health, access and', 'equity'], 'Health, access and equity')]


def evidence_model():
    # desktop: five stages on one straight line; the gold dot marks the outcome
    Y = 30
    xs = [12 + 140 * i for i in range(5)]
    d = [L(12, Y, 702, Y, NAVY, 1.75), arrow(708, Y, 0, NAVY)]
    for i, (x, (name, lines, _)) in enumerate(zip(xs, EVIDENCE)):
        last = i == 4
        d.append(focus(x + 6, Y) if last else dot(x + 4.5, Y, NAVY, 4.5))
        d.append(T(x, Y + 32, name, 16, GOLD_T if last else NAVY, weight='bold'))
        d += [T(x, Y + 54 + 16 * j, s, 12.5, MUTED) for j, s in enumerate(lines)]
    desk = svg(720, 112, EM_TITLE, d)

    X, TX = 18, 38
    m, dots, y = [], [], 8
    for i, (name, _, line) in enumerate(EVIDENCE):
        dots.append((y + 11, i == 4))
        m += [T(TX, y + 16, name, 16, GOLD_T if i == 4 else NAVY, weight='bold'), T(TX, y + 36, line, 13, MUTED)]
        y += 58
    m = [L(X, dots[0][0], X, dots[-1][0], NAVY, 1.75)] + \
        [focus(X, cy) if last else dot(X, cy, NAVY, 5) for cy, last in dots] + m
    return desk, svg(360, y - 4, EM_TITLE, m)


# ============================================================ 0. opening graphic
SH_TITLE = ('Evaluation planned late compared with evaluation planned from the start. Planned late: investment '
            'approved, procurement and award, service launch, then evaluation commissioned, one step at a time and '
            'often by different teams, with baseline and comparator left until the end. Planned from the start: '
            'clinical pathways, funding mechanisms and information requirements designed together before award, '
            'leading to Gate 1 before award, Gate 2 before launch and Gate 3 before scale.')
LATE = [('Investment', 'approved'), ('Procurement', 'and award'), ('Service', 'launch'), ('Evaluation', 'commissioned')]
PARTS = [('Clinical', 'pathways'), ('Funding', 'mechanisms'), ('Information', 'requirements')]
SHIFT_GATES = [('Gate 1', 'Before award'), ('Gate 2', 'Before launch'), ('Gate 3', 'Before scale')]
LATE_NOTES = ['Often a different team at each step', 'Baseline and comparator left until the end']


def shift():
    # desktop: two panels side by side, the same idea planned late (left) and from the start (right)
    d = [T(14, 22, 'Evaluation planned late', 13, MUTED, weight='bold'),
         T(14, 40, 'One step at a time', 12, MUTED),
         T(386, 22, 'Evaluation planned from the start', 13, NAVY, weight='bold'),
         T(386, 40, 'Designed together before award', 12, MUTED),
         L(360, 10, 360, 200)]
    # left: a straight, inactive line; the steps follow one another
    LY, lxs = 96, [20, 104, 188, 262]
    d.append(L(lxs[0], LY, lxs[-1], LY, MUTED, 1.5))
    for x, (a, b) in zip(lxs, LATE):
        d += [dot(x, LY, MUTED, 4.5), T(x - 4.5, LY + 24, a, 12, NAVY), T(x - 4.5, LY + 39, b, 12, NAVY)]
    for j, s in enumerate(LATE_NOTES):
        d += [L(14, 162 + 20 * j, 22, 162 + 20 * j, MUTED, 1.5), T(30, 166 + 20 * j, s, 12, MUTED)]
    # the shift
    d += [L(340, LY, 376, LY, NAVY, 1.5), arrow(380, LY, 0, NAVY, 1.5, 7)]
    # right: three parts designed together, meeting at Gate 1, then the later gates on one line
    GY, gxs, pxs, PT = 150, [406, 532, 658], [430, 546, 662], 92
    for x, (a, b) in zip(pxs, PARTS):
        d += [T(x, 60, a, 12, TEAL_D, 'middle', 'bold'), T(x, 75, b, 12, TEAL_D, 'middle', 'bold')]
    BUS = 120   # the three parts join one line, which leads to Gate 1
    for x in pxs:
        d += [L(x, PT + 5, x, BUS, TEAL, 1.75), dot(x, PT, TEAL, 4.5)]
    d += [L(gxs[0], BUS, pxs[-1], BUS, TEAL, 1.75), L(gxs[0], BUS, gxs[0], GY - 8, TEAL, 1.75)]
    d += [L(gxs[0] + 7, GY, 700, GY, NAVY, 1.75), arrow(706, GY, 0, NAVY), focus(gxs[0], GY)]
    for i, (x, (g, when)) in enumerate(zip(gxs, SHIFT_GATES)):
        if i:
            d.append(dot(x, GY, NAVY, 4.5))
        d += [T(x, GY + 24, g, 13, GOLD_T if i == 0 else NAVY, 'middle', 'bold'), T(x, GY + 40, when, 12, MUTED, 'middle')]
    desk = svg(720, 206, SH_TITLE, d)

    # phone: planned late first, then planned from the start
    X, TX = 18, 38
    m = [T(6, 20, 'Evaluation planned late', 15, MUTED, weight='bold'), T(6, 40, 'One step at a time', 13, MUTED)]
    y0 = 66
    m.append(L(X, y0, X, y0 + 26 * 3, MUTED, 1.5))
    for i, (a, b) in enumerate(LATE):
        m += [dot(X, y0 + 26 * i, MUTED, 4.5), T(TX, y0 + 26 * i + 5, f'{a} {b}', 13, NAVY)]
    y = y0 + 26 * 3 + 32
    for s in LATE_NOTES:
        m += [L(8, y - 4, 22, y - 4, MUTED, 1.5), T(TX, y, s, 13, MUTED)]
        y += 20
    y += 6
    m += [L(6, y, 354, y), L(180, y + 8, 180, y + 26, NAVY, 1.5), arrow(180, y + 30, 90, NAVY, 1.5, 7)]
    y += 56
    m += [T(6, y, 'Evaluation planned from the start', 15, NAVY, weight='bold'),
          T(6, y + 20, 'Designed together before award', 13, MUTED)]
    y += 48
    top = y - 5
    for a, b in PARTS:
        m += [dot(X, y - 5, TEAL, 4.5), T(TX, y, f'{a} {b}', 13, TEAL_D, weight='bold')]
        y += 24
    gy = y + 10
    m.append(L(X, top, X, gy - 7, TEAL, 1.75))
    m.append(focus(X, gy))
    m += [T(TX, gy + 5, 'Gate 1: before award', 13, GOLD_T, weight='bold')]
    y = gy
    for g, when in SHIFT_GATES[1:]:
        m.append(L(X, y + 7, X, y + 34, NAVY, 1.75))
        y += 40
        m += [dot(X, y, NAVY, 4.5), T(TX, y + 5, f'{g}: {when.lower()}', 13, NAVY, weight='bold')]
    m += [L(X, y + 5, X, y + 24, NAVY, 1.75), arrow(X, y + 28, 90, NAVY)]
    return desk, svg(360, y + 40, SH_TITLE, m)


GRAPHICS = [
    (INSIGHTS, 'esbi-shift', shift),
    (INSIGHTS, 'esbi-investment-to-impact', lifecycle),
    (INSIGHTS, 'esbi-evidence-model', evidence_model),
]
