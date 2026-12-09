"""Insights article graphics (insights/evaluation-starts-before-investment.md).

Five conceptual figures, drawn from the author's brief and the article text:
  1. Fragmented and integrated investment design
  2. From investment to impact: seven stages and three decision gates
  3. The whole patient pathway and the counterfactual
  4. What the innovation actually costs: a hypothetical worked example
  5. The dashboard is only the visible part

Colour has one meaning throughout: navy for the main line and text, teal for
analytical and implementation processes, gold only for genuine decision points.
Figure 4 uses the article's own hypothetical figures; nothing else shows data.
"""
import os

from pwa_style import *  # noqa: F401,F403  colours, font and drawing helpers

DESIGN_SYSTEM = '1.2'   # drawn with the v1.2 label floors (13px on screen)

INSIGHTS = os.path.join(ROOT, 'assets', 'images', 'insights')


def lines_at(x, y, items, size=12, fill=MUTED, step=15, anchor='start', weight=None):
    return [T(x, y + step * j, s, size, fill, anchor, weight) for j, s in enumerate(items)]


def ddot(x1, y1, x2, y2, colour=TEAL, sw=1.5, size=5):
    """A short dashed line with an arrowhead at each end: movement both ways."""
    import math
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return [L(x1, y1, x2, y2, colour, sw, '3 3'), arrow(x2, y2, ang, colour, sw, size), arrow(x1, y1, ang + 180, colour, sw, size)]


# ============================================================ 1. fragmented and integrated design
F1_TITLE = ('Fragmented and integrated investment design. Fragmented: appraisal, procurement, service delivery and '
            'evaluation decided separately, one after another. Integrated: clinical pathways, funding mechanisms and '
            'information requirements designed together before award, then implementation and learning, evaluation, '
            'and evidence-informed commissioning decisions to continue, adapt, scale or withdraw.')
FRAG = ['Appraisal', 'Procurement', 'Service delivery', 'Evaluation']
STRANDS = ['Clinical pathways', 'Funding mechanisms', 'Information requirements']
STRAND_W = [109, 134, 157]   # widths at 13 bold, Arial metrics


def design():
    d = []
    # fragmented: four separate segments, one after another
    d += [T(12, 28, 'Fragmented', 13, MUTED, weight='bold'), T(12, 44, 'investment design', 13, MUTED, weight='bold'),
          T(12, 62, 'Decisions made separately', 12, MUTED)]
    SEGL, SEGG = 105, 34
    for i, s in enumerate(FRAG):
        x = 186 + (SEGL + SEGG) * i
        d += [T(x - 4.5, 30, s, 13, NAVY), L(x, 46, x + SEGL, 46, MUTED, 1.5), dot(x, 46, MUTED, 4.5),
              L(x + SEGL, 40, x + SEGL, 52, MUTED, 1.5)]
    d.append(L(12, 86, 708, 86))
    # integrated: three strands converge, then one line to the decision
    d += [T(12, 120, 'Integrated', 13, NAVY, weight='bold'), T(12, 136, 'investment design', 13, NAVY, weight='bold'),
          T(12, 154, 'Designed together', 12, MUTED), T(12, 169, 'before award', 12, MUTED)]
    CX, CY = 400, 150
    for j, (s, sw) in enumerate(zip(STRANDS, STRAND_W)):
        y = 118 + 32 * j
        d.append(T(186, y + 4, s, 13, TEAL_D, weight='bold'))
        x0 = 186 + sw + 10
        if j == 1:
            d.append(L(x0, CY, CX, CY, TEAL, 1.75))
        else:
            d.append(P(f'M{x0} {y} L{CX - 34} {y} C{CX - 14} {y} {CX - 8} {CY} {CX} {CY}', TEAL, 1.75))
    xs = [418, 520, 603]
    d += [L(CX, CY, xs[-1], CY, NAVY, 1.75), dot(xs[0], CY, NAVY, 4.5), dot(xs[1], CY, NAVY, 4.5), focus(xs[2], CY)]
    d += lines_at(xs[0] - 4.5, CY + 26, ['Implementation', 'and learning'], 12, NAVY, 15, weight='bold')
    d += lines_at(xs[1] - 4.5, CY + 26, ['Evaluation'], 12, NAVY, 15, weight='bold')
    d += lines_at(xs[2] - 4.5, CY + 26, ['Evidence-informed', 'commissioning', 'decisions'], 12, GOLD_T, 15, weight='bold')
    d += lines_at(xs[2] - 4.5, CY + 74, ['Continue, adapt,', 'scale or withdraw'], 12, MUTED, 15)
    desk = svg(720, 246, F1_TITLE, d)

    # phone: fragmented first, then integrated, both running down the page
    X, TX = 18, 38
    m = [T(6, 20, 'Fragmented investment design', 15, MUTED, weight='bold'), T(6, 39, 'Decisions made separately', 13, MUTED)]
    y = 66
    for s in FRAG:
        m += [L(X, y, X, y + 16, MUTED, 1.5), dot(X, y, MUTED, 4.5), T(TX, y + 5, s, 13, NAVY)]
        y += 30
    y += 4
    m.append(L(6, y, 354, y))
    y += 28
    m += [T(6, y, 'Integrated investment design', 15, NAVY, weight='bold'), T(6, y + 19, 'Designed together before award', 13, MUTED)]
    y += 46
    top = y - 5
    for s in STRANDS:
        m += [dot(X, y - 5, TEAL, 4.5), T(TX, y, s, 13, TEAL_D, weight='bold')]
        y += 24
    cy = y + 6
    m += [L(X, top, X, cy, TEAL, 1.75), L(X, cy, X, cy + 92, NAVY, 1.75)]
    for i, s in enumerate(['Implementation and learning', 'Evaluation']):
        yy = cy + 24 + 34 * i
        m += [dot(X, yy, NAVY, 4.5), T(TX, yy + 5, s, 13, NAVY, weight='bold')]
    yy = cy + 92
    m += [focus(X, yy), T(TX, yy + 5, 'Evidence-informed commissioning', 13, GOLD_T, weight='bold'),
          T(TX, yy + 22, 'decisions', 13, GOLD_T, weight='bold'),
          T(TX, yy + 41, 'Continue, adapt, scale or withdraw', 13, MUTED)]
    return desk, svg(360, yy + 56, F1_TITLE, m)


# ============================================================ 2. lifecycle
F2_TITLE = ('From investment to impact: seven stages and three decision gates. 1 Define: an agreed problem statement. '
            '2 Appraise: an initial investment case. 3 Design: an intervention design and evaluation framework. Gate 1, '
            'before award. 4 Embed: operational and evidence readiness. Gate 2, before launch. 5 Learn and adapt: '
            'documented learning and adaptations. 6 Evaluate: independent evaluation findings. Gate 3, before scale. '
            '7 Decide: a decision to continue, adapt, scale or withdraw. Learning may lead back to earlier stages. '
            'Patient involvement, partnership working, economic analysis, independent challenge and digital '
            'infrastructure run throughout.')
STAGES = [(['Define'], ['Agreed problem', 'statement']),
          (['Appraise'], ['Initial', 'investment case']),
          (['Design'], ['Intervention', 'design and', 'evaluation', 'framework']),
          (['Embed'], ['Operational and', 'evidence', 'readiness']),
          (['Learn and', 'adapt'], ['Documented', 'learning and', 'adaptations']),
          (['Evaluate'], ['Independent', 'evaluation', 'findings']),
          (['Decide'], ['Continue, adapt,', 'scale or', 'withdraw'])]
PHONE_STAGES = [('Define', 'Agreed problem statement'), ('Appraise', 'Initial investment case'),
                ('Design', 'Intervention design and evaluation framework'), ('Embed', 'Operational and evidence readiness'),
                ('Learn and adapt', 'Documented learning and adaptations'), ('Evaluate', 'Independent evaluation findings'),
                ('Decide', 'Continue, adapt, scale or withdraw')]
GATES = {2: ('Gate 1', 'Before award'), 3: ('Gate 2', 'Before launch'), 5: ('Gate 3', 'Before scale')}
FOUNDATIONS = ['Patient involvement', 'Partnership working', 'Economic analysis', 'Independent challenge',
               'Digital infrastructure']
FOUND_W = [105, 106, 99, 121, 107]   # widths at 12 units, Arial metrics
LOOP_LABEL = 'Learning may lead back to earlier stages'


def lifecycle():
    W, w, g, G = 720, 85, 12, 22
    xs, x = [], 12
    for i in range(7):
        xs.append(x)
        x += w + (G if i in GATES else g)
    gate_x = {i: xs[i] + w + G / 2 for i in GATES}
    Y, NAME, OUT, BOTTOM = 70, 96, 132, 186
    d = []
    for i, (gname, when) in GATES.items():
        gx = gate_x[i]
        d += [T(gx, 24, gname, 13, GOLD_T, 'middle', 'bold'), T(gx, 40, when, 12, GOLD_T, 'middle'),
              L(gx, 48, gx, BOTTOM, GOLD, 1.75)]
    d += [L(12, Y, 702, Y, TEAL, 1.75), arrow(708, Y, 0, TEAL)]
    for i, (x, (names, out)) in enumerate(zip(xs, STAGES)):
        d += [dot(x + 4.5, Y, TEAL, 4.5), T(x, NAME, str(i + 1), 13, TEAL_D, weight='bold')]
        d += [T(x + 12, NAME + 16 * j, s, 13, NAVY, weight='bold') for j, s in enumerate(names)]
        d += lines_at(x, OUT, out, 12, NAVY, 15)
    lx, rx, ly = xs[0] + 4.5, xs[4] + 4.5, 206
    d += [P(f'M{rx:g} {BOTTOM + 4} L{rx:g} {ly} L{lx:g} {ly} L{lx:g} {BOTTOM + 8}', TEAL, 1.5, '4 4'),
          arrow(lx, BOTTOM + 4, -90, TEAL, 1.5, 7), T((lx + rx) / 2, ly + 20, LOOP_LABEL, 12, TEAL_D, 'middle')]
    d += [L(12, 246, 708, 246), T(12, 270, 'Running throughout', 12, MUTED, weight='bold')]
    x = 12
    for s, sw in zip(FOUNDATIONS, FOUND_W):
        d += [dot(x + 4.5, 287.5, MUTED, 4), T(x + 14, 292, s, 12, NAVY)]
        x += 14 + sw + 18
    desk = svg(W, 306, F2_TITLE, d)

    X, TX = 18, 38
    m, y, dots, stage_y = [], 8, [], {}
    for i, (name, out) in enumerate(PHONE_STAGES):
        stage_y[i] = y + 11
        dots.append(y + 11)
        m += [T(TX, y + 16, f'{i + 1}', 15, TEAL_D, weight='bold'), T(TX + 16, y + 16, name, 15, NAVY, weight='bold'),
              T(TX, y + 36, out, 13, NAVY)]
        y += 52
        if i in GATES:
            gname, when = GATES[i]
            m += [L(6, y, 330, y, GOLD, 1.75), T(TX, y + 20, f'{gname}: {when.lower()}', 13, GOLD_T, weight='bold')]
            y += 36
    end = y - 6
    m = [L(X, stage_y[0], X, end, TEAL, 1.75), arrow(X, end + 6, 90, TEAL)] + [dot(X, cy, TEAL, 5) for cy in dots] + m
    m += [P(f'M330 {stage_y[4]:g} L346 {stage_y[4]:g} L346 {stage_y[0]:g} L334 {stage_y[0]:g}', TEAL, 1.5, '4 4'),
          arrow(330, stage_y[0], 180, TEAL, 1.5, 7)]
    y = end + 32
    m += [P(f'M8 {y - 4} L30 {y - 4}', TEAL, 1.5, '4 4'), T(TX, y, LOOP_LABEL, 13, TEAL_D)]
    y += 26
    m += [L(6, y, 354, y), T(6, y + 24, 'Running throughout', 13, MUTED, weight='bold')]
    y += 24
    for s in FOUNDATIONS:
        y += 22
        m += [dot(X, y - 4.5, MUTED, 4), T(TX, y, s, 13, NAVY)]
    return desk, svg(360, y + 14, F2_TITLE, m)


# ============================================================ 3. decision gates
F_GATES_TITLE = ('The three decision gates. Gate 1, before award: is the proposed investment justified, and what do we '
                 'expect to learn from it? It draws on need and strategic fit, the intervention and its theory of change, '
                 'delivery capability, economics and investment risk, evidence readiness, and adoption and financing; the '
                 'funder can award funding, commission further design and feasibility work, revise the proposal or decide '
                 'not to proceed. Gate 2, before launch: are the arrangements in place to deliver the intervention and '
                 'generate the evidence required? It draws on agreed pathways and responsibilities, data access and tested '
                 'extracts, baseline and comparator arrangements, resource-use and financial reporting, and evaluation '
                 'responsibilities and independence safeguards; the parties can proceed, close material gaps before launch, '
                 'or reconsider what can reasonably be achieved. Gate 3, before scale: do the findings and the financing case '
                 'justify further investment? It draws on outcomes and reach, additionality where feasible, comparative '
                 'economic findings, recurrent resources and budget impact, implementation learning and the position of '
                 'prospective commissioners; the options are to scale, adapt and retest, continue at the existing level or '
                 'withdraw.')
GATE_NAMES = [('Gate 1', 'Before award'), ('Gate 2', 'Before launch'), ('Gate 3', 'Before scale')]
GATE_Q = [['Is the proposed investment', 'justified, and what do we', 'expect to learn from it?'], ['Are the arrangements in', 'place to deliver the', 'intervention and generate', 'the evidence required?'], ['Do the findings and the', 'financing case justify further', 'investment?']]
GATE_E = [[['Need and strategic fit'], ['Intervention and theory of change'], ['Delivery capability'], ['Economics and investment risk'], ['Evidence readiness'], ['Adoption and financing']], [['Agreed patient pathways and', 'organisational responsibilities'], ['Data access, information governance', 'and tested data extracts'], ['Baseline evidence and comparator', 'arrangements'], ['Resource-use and financial reporting', 'requirements'], ['Evaluation responsibilities and', 'independence safeguards']], [['Patient outcomes and reach among', 'priority populations'], ['Evidence of additionality, where', 'feasible'], ['Comparative economic findings'], ['Recurrent resource requirements and', 'budget impact'], ['Implementation learning and delivery', 'dependencies'], ['The position of prospective', 'commissioners and financing partners']]]
GATE_D = [[['Award funding'], ['Commission further design', 'and feasibility work'], ['Revise the proposal'], ['Decide not to proceed']], [['Proceed to launch'], ['Close material gaps before', 'launch'], ['Reconsider what the', 'intervention and evaluation', 'can reasonably be', 'expected to achieve']], [['Scale the intervention'], ['Adapt and retest it'], ['Continue at its existing level'], ['Withdraw investment']]]
PHONE_Q = [['Is the proposed investment justified, and what do we', 'expect to learn from it?'], ['Are the arrangements in place to deliver the', 'intervention and generate the evidence required?'], ['Do the findings and the financing case justify further', 'investment?']]
PHONE_E = [[['Need and strategic fit'], ['Intervention and theory of change'], ['Delivery capability'], ['Economics and investment risk'], ['Evidence readiness'], ['Adoption and financing']], [['Agreed patient pathways and organisational', 'responsibilities'], ['Data access, information governance and tested data', 'extracts'], ['Baseline evidence and comparator arrangements'], ['Resource-use and financial reporting requirements'], ['Evaluation responsibilities and independence', 'safeguards']], [['Patient outcomes and reach among priority populations'], ['Evidence of additionality, where feasible'], ['Comparative economic findings'], ['Recurrent resource requirements and budget impact'], ['Implementation learning and delivery dependencies'], ['The position of prospective commissioners and', 'financing partners']]]
PHONE_D = [[['Award funding'], ['Commission further design and feasibility work'], ['Revise the proposal'], ['Decide not to proceed']], [['Proceed to launch'], ['Close material gaps before launch'], ['Reconsider what the intervention and evaluation can', 'reasonably be expected to achieve']], [['Scale the intervention'], ['Adapt and retest it'], ['Continue at its existing level'], ['Withdraw investment']]]


def gates():
    QX, EX, DX = 124, 306, 548
    d = [T(QX, 20, 'The question', 12, MUTED, weight='bold'), T(EX, 20, 'The decision draws on', 12, MUTED, weight='bold'),
         T(DX, 20, 'Possible decisions', 12, GOLD_T, weight='bold'), L(12, 32, 708, 32, NAVY, 1.25)]
    y = 32
    for i in range(3):
        top = y
        name, when = GATE_NAMES[i]
        d += [T(20, top + 24, name, 15, GOLD_T, weight='bold'), T(20, top + 42, when, 13, NAVY)]
        d += lines_at(QX, top + 24, GATE_Q[i], 13, NAVY, 17)
        h = [42, 24 + 17 * (len(GATE_Q[i]) - 1)]
        yy = top + 24
        for item in GATE_E[i]:
            d.append(dot(EX + 3, yy - 4, MUTED, 2))
            d += lines_at(EX + 12, yy, item, 12, MUTED, 15)
            yy += 15 * len(item) + 5
        h.append(yy - top - 20)
        yy = top + 24
        for item in GATE_D[i]:
            d.append(dot(DX + 3, yy - 4, GOLD, 2.5))
            d += lines_at(DX + 12, yy, item, 12, NAVY, 15)
            yy += 15 * len(item) + 5
        h.append(yy - top - 20)
        y = top + max(h) + 18
        d.append(L(12, top + 12, 12, y - 12, GOLD, 2))   # the gate, as in Figure 2
        d.append(L(12, y, 708, y, LINE if i < 2 else NAVY, 1.25 if i == 2 else 1))
    desk = svg(720, y + 6, F_GATES_TITLE, d)

    m, y = [], 4
    for i in range(3):
        name, when = GATE_NAMES[i]
        m += [L(6, y + 6, 6, y + 26, GOLD, 2), T(16, y + 20, f'{name}: {when.lower()}', 16, GOLD_T, weight='bold')]
        y += 44
        m += lines_at(6, y, PHONE_Q[i], 14, NAVY, 19)
        y += 19 * len(PHONE_Q[i]) + 10
        m.append(T(6, y, 'The decision draws on', 13, MUTED, weight='bold'))
        y += 21
        for item in PHONE_E[i]:
            m.append(dot(9, y - 4.5, MUTED, 2.25))
            m += lines_at(20, y, item, 13, MUTED, 17)
            y += 17 * len(item) + 4
        y += 10
        m.append(T(6, y, 'Possible decisions', 13, GOLD_T, weight='bold'))
        y += 21
        for item in PHONE_D[i]:
            m.append(dot(9, y - 4.5, GOLD, 2.75))
            m += lines_at(20, y, item, 13, NAVY, 17)
            y += 17 * len(item) + 4
        y += 12
        m.append(L(6, y, 354, y, LINE if i < 2 else NAVY, 1.25 if i == 2 else 1))
        y += 8
    return desk, svg(360, y + 2, F_GATES_TITLE, m)


# ============================================================ 3. patient pathway
F3_TITLE = ('The whole patient pathway in five stages: reach, unique people and priority populations; engage, assessment '
            'and eligibility; link, referral and attendance; treat, treatment initiation and continuity; outcome, '
            'health, access and equity. Beneath it runs the counterfactual, what would have happened without the '
            'intervention. The difference can arise at any stage. People may enter, leave or re-enter at any stage.')
PATH = [('Reach', ['Unique people and', 'priority populations'], 'Unique people and priority populations'),
        ('Engage', ['Assessment and', 'eligibility'], 'Assessment and eligibility'),
        ('Link', ['Referral and', 'attendance'], 'Referral and attendance'),
        ('Treat', ['Treatment initiation', 'and continuity'], 'Treatment initiation and continuity'),
        ('Outcome', ['Health, access and', 'equity'], 'Health, access and equity')]
KEY3 = [('diff', 'Additionality: the difference can arise at any stage'),
        ('cf', 'Counterfactual: what would have happened without the intervention'),
        ('move', 'People may enter, leave or re-enter at any stage')]


def key3(kind, x, y):
    if kind == 'diff':
        return [L(x + 4.5, y - 12, x + 4.5, y + 2, NAVY, 1.25)]
    if kind == 'cf':
        return [L(x, y - 4, x + 18, y - 4, MUTED, 1.5, '5 4')]
    return ddot(x, y - 4, x + 18, y - 4, TEAL, 1.5, 4)


def pathway():
    xs = [12 + 140 * i for i in range(5)]
    Y, CF = 78, 146
    d = [L(14, Y, 700, Y, NAVY, 1.75), arrow(706, Y, 0, NAVY), L(14, CF, 700, CF, MUTED, 1.5, '5 4')]
    for i, (x, (name, lines, _)) in enumerate(zip(xs, PATH)):
        cx = x + 4.5
        d += [T(x, 20, name, 15, NAVY, weight='bold')] + lines_at(x, 40, lines, 12, MUTED, 15)
        d += [L(cx, Y + 6, cx, CF - 5, NAVY, 1.25), dot(cx, CF, MUTED, 3.5), dot(cx, Y, NAVY, 4.5)]
        if i < 4:
            d += ddot(cx + 70, Y + 10, cx + 70, Y + 34, TEAL, 1.5, 4)
    y = 182
    for kind, s in KEY3:
        d += key3(kind, 12, y) + [T(40, y, s, 12, NAVY if kind == 'diff' else MUTED)]
        y += 20
    desk = svg(720, 232, F3_TITLE, d)

    XC, XP, TX = 10, 28, 46
    m, ys, y = [], [], 18
    for i, (name, _, line) in enumerate(PATH):
        ys.append(y)
        m += [T(TX, y + 5, name, 15, NAVY, weight='bold'), T(TX, y + 24, line, 13, MUTED)]
        if i < 4:
            m += ddot(XP + 6, y + 40, XP + 30, y + 40, TEAL, 1.5, 4)
        y += 62
    end = ys[-1]
    m = [L(XP, ys[0], XP, end + 22, NAVY, 1.75), arrow(XP, end + 28, 90, NAVY),
         L(XC, ys[0], XC, end + 24, MUTED, 1.5, '5 4')] + \
        [e for yy in ys for e in (L(XC + 4, yy, XP - 5, yy, NAVY, 1.25), dot(XC, yy, MUTED, 3.5), dot(XP, yy, NAVY, 4.5))] + m
    y = end + 62
    m.append(L(6, y - 20, 354, y - 20))
    for kind, s in [('diff', ['Additionality: the difference can', 'arise at any stage']),
                    ('cf', ['Counterfactual: what would have', 'happened without the intervention']),
                    ('move', ['People may enter, leave or', 're-enter at any stage'])]:
        if kind == 'diff':
            m.append(L(16, y - 6, 34, y - 6, NAVY, 1.25))
        else:
            m += key3(kind, 14, y)
        m += lines_at(TX, y, s, 13, NAVY if kind == 'diff' else MUTED, 17)
        y += 44
    return desk, svg(360, y - 14, F3_TITLE, m)


# ============================================================ 4. cost
F4_TITLE = ('What does the innovation actually cost? A hypothetical worked example in thousands of pounds. Grant '
            'expenditure, the amount spent from the grant: 100, of which 80 routine expenditure and 20 one-off '
            'mobilisation. Illustrative economic cost, all resources used: 130, adding 30 of staff resources funded '
            'elsewhere. Recurrent resource requirement, excluding one-off mobilisation: 110, made up of 80 routine '
            'expenditure and 30 staff resources funded elsewhere.')
ROWS = [(['Grant expenditure'], 'Spent from the grant', [('r', 80), ('m', 20)], 100),
        (['Illustrative economic cost'], 'All resources used', [('r', 80), ('m', 20), ('s', 30)], 130),
        (['Recurrent resource', 'requirement'], 'Excluding one-off mobilisation', [('r', 80), ('s', 30)], 110)]
SEG = {'r': ('Routine expenditure', NAVY, WHITE), 'm': ('Mobilisation (one-off)', PANEL, NAVY),
       's': ('Staff resources funded elsewhere', TEAL_D, WHITE)}


def seg(kind, x, y, w, h):
    _, fill, text = SEG[kind]
    out = [R(x, y, w, h, fill)]
    if kind == 'm':
        out.append(R(x + 0.75, y + 0.75, w - 1.5, h - 1.5, None, MUTED, 1.25, dash='4 3'))
    return out, text


def cost():
    X0, S, H = 212, 2.9, 30
    tops = [14, 80, 146]
    d = []
    for k in range(0, 141, 20):
        x = X0 + k * S
        d += [L(x, 6, x, 190, LINE, 1), T(x, 210, str(k), 12, MUTED, 'middle')]
    d += [L(X0, 190, X0 + 140 * S, 190, MUTED, 1), T(X0 + 140 * S, 228, '£ thousands', 12, MUTED, 'end')]
    for top, (names, sub, parts, total) in zip(tops, ROWS):
        ny = top + 12 if len(names) == 1 else top + 4
        d += lines_at(198, ny, names, 13, NAVY, 15, 'end', 'bold')
        d.append(T(198, ny + 15 * len(names) + 2, sub, 12, MUTED, 'end'))
        x = X0
        for kind, v in parts:
            shapes, tcol = seg(kind, x, top, v * S, H)
            d += shapes + [T(x + v * S / 2, top + 20, f'£{v}k', 13, tcol, 'middle', 'bold')]
            x += v * S
        d.append(T(x + 8, top + 20, f'£{total}k', 14, NAVY, weight='bold'))
    x = 12
    for kind in ('r', 'm', 's'):
        name, fill, _ = SEG[kind]
        shapes, _ = seg(kind, x, 248, 16, 12)
        d += shapes + [T(x + 22, 259, name, 12, NAVY)]
        x += 22 + {'r': 107, 'm': 112, 's': 179}[kind] + 22
    desk = svg(720, 272, F4_TITLE, d)

    X0, S, H = 10, 2.1, 28
    m, y = [], 20
    for names, sub, parts, total in ROWS:
        m += [T(6, y, ' '.join(names), 14, NAVY, weight='bold'), T(6, y + 18, sub, 13, MUTED)]
        top = y + 28
        x = X0
        for kind, v in parts:
            shapes, tcol = seg(kind, x, top, v * S, H)
            m += shapes + [T(x + v * S / 2, top + 19, f'£{v}k', 13, tcol, 'middle', 'bold')]
            x += v * S
        m.append(T(x + 6, top + 19, f'£{total}k', 14, NAVY, weight='bold'))
        y = top + H + 34
    ax = y - 16
    m.append(L(X0, ax, X0 + 140 * S, ax, MUTED, 1))
    for k in range(0, 141, 20):
        m += [L(X0 + k * S, ax, X0 + k * S, ax + 4, MUTED, 1), T(X0 + k * S, ax + 20, str(k), 13, MUTED, 'middle')]
    m.append(T(X0 + 140 * S, ax + 40, '£ thousands', 13, MUTED, 'end'))
    y = ax + 66
    for kind in ('r', 'm', 's'):
        shapes, _ = seg(kind, 6, y - 11, 16, 12)
        m += shapes + [T(30, y, SEG[kind][0], 13, NAVY)]
        y += 22
    return desk, svg(360, y - 6, F4_TITLE, m)


# ============================================================ 5. dashboard
F5_TITLE = ('The dashboard is only the visible part. Above the surface: decision support and dashboards, with reports, '
            'visualisations and interactive scenarios. Underneath, the analytical infrastructure: economic and '
            'evaluation methods (resource use, costs, additionality and value for money) and clinical and pathway '
            'logic (patient journeys, activity and service definitions), side by side; data integration, validation '
            'and governance (linkage, consistent definitions, quality assurance and secure access); and the underlying '
            'data sources (patient activity, workforce, finance and outcomes). AI can assist across these layers: '
            'extraction, classification, quality checks and analysis.')


def dashboard():
    # desktop: text one size up from the v1.2 floor so it stays readable in print
    d = [T(12, 26, 'Decision support and dashboards', 15, NAVY, weight='bold'),
         T(12, 47, 'Reports, visualisations and interactive scenarios', 13, MUTED),
         T(508, 58, 'Visible', 13, MUTED, 'end'),
         L(12, 66, 508, 66, NAVY, 2.5),
         T(508, 84, 'Underneath', 13, MUTED, 'end'),
         T(12, 100, 'Analytical infrastructure', 13, MUTED, weight='bold'),
         L(12, 114, 250, 114, TEAL, 2), L(276, 114, 508, 114, TEAL, 2), L(263, 122, 263, 178, LINE, 1),
         T(12, 136, 'Economic and evaluation methods', 14, NAVY, weight='bold'),
         T(276, 136, 'Clinical and pathway logic', 14, NAVY, weight='bold')]
    d += lines_at(12, 156, ['Resource use, costs, additionality', 'and value for money'], 13, MUTED, 17)
    d += lines_at(276, 156, ['Patient journeys, activity and', 'service definitions'], 13, MUTED, 17)
    d += [L(12, 196, 508, 196), T(12, 218, 'Data integration, validation and governance', 14, NAVY, weight='bold'),
          T(12, 238, 'Linkage, consistent definitions, quality assurance and secure access', 13, MUTED),
          L(12, 256, 508, 256), T(12, 278, 'Underlying data sources', 14, NAVY, weight='bold'),
          T(12, 298, 'Patient activity, workforce, finance and outcomes', 13, MUTED)]
    d.append(P('M526 114 L534 114 L534 302 L526 302', TEAL, 1.5, '4 4'))
    d += lines_at(548, 136, ['AI can assist across', 'these layers'], 14, NAVY, 18, weight='bold')
    d += lines_at(548, 178, ['Extraction, classification,', 'quality checks and', 'analysis'], 13, MUTED, 17)
    desk = svg(720, 314, F5_TITLE, d)

    m = [T(6, 22, 'Decision support and dashboards', 15, NAVY, weight='bold'),
         T(6, 42, 'Reports, visualisations and interactive', 13, MUTED), T(6, 59, 'scenarios', 13, MUTED),
         T(354, 72, 'Visible', 13, MUTED, 'end'), L(6, 80, 354, 80, NAVY, 2.5), T(354, 98, 'Underneath', 13, MUTED, 'end')]
    y, TX = 122, 20
    blocks = [('Economic and evaluation methods', ['Resource use, costs, additionality and', 'value for money'], True),
              ('Clinical and pathway logic', ['Patient journeys, activity and service', 'definitions'], True),
              ('Data integration, validation and', ['Linkage, consistent definitions, quality', 'assurance and secure access'], False),
              ('Underlying data sources', ['Patient activity, workforce, finance and', 'outcomes'], False)]
    top = y - 14
    for i, (h, ls, analytical) in enumerate(blocks):
        if analytical:
            m.append(L(TX, y - 18, 200, y - 18, TEAL, 2))
        m.append(T(TX, y, h, 14, NAVY, weight='bold'))
        if i == 2:
            y += 18
            m.append(T(TX, y, 'governance', 14, NAVY, weight='bold'))
        m += lines_at(TX, y + 19, ls, 13, MUTED, 17)
        y += 19 + 17 * len(ls) + 26
    bottom = y - 30
    m.append(P(f'M10 {top} L6 {top} L6 {bottom} L10 {bottom}', TEAL, 1.5, '4 4'))
    y += 4
    m += [L(6, y - 18, 354, y - 18), P(f'M6 {y - 4} L22 {y - 4}', TEAL, 1.5, '4 4'),
          T(TX + 10, y, 'AI can assist across these layers', 14, NAVY, weight='bold'),
          T(TX + 10, y + 19, 'Extraction, classification, quality checks', 13, MUTED), T(TX + 10, y + 36, 'and analysis', 13, MUTED)]
    return desk, svg(360, y + 50, F5_TITLE, m)


GRAPHICS = [
    (INSIGHTS, 'esbi-fig1-design', design),
    (INSIGHTS, 'esbi-fig2-investment-to-impact', lifecycle),
    (INSIGHTS, 'esbi-gates', gates),
    (INSIGHTS, 'esbi-fig3-patient-pathway', pathway),
    (INSIGHTS, 'esbi-fig4-cost', cost),
    (INSIGHTS, 'esbi-fig5-dashboard', dashboard),
]
