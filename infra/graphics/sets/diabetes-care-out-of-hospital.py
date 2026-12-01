"""Diabetes case study graphics (case-studies/diabetes-care-out-of-hospital.md).

Three conceptual figures. None of them shows data: no counts, proportions,
costs, thresholds or observed movement between levels of need. Each caption
on the page says so.
"""
from pwa_style import *  # noqa: F401,F403  colours, font and drawing helpers

DESIGN_SYSTEM = '1.2'   # drawn with the v1.2 label floors (13px on screen)

# Levels of need are ordered, so they use the sequential chart colours from the
# design system guide (style-guide/README.md, "Charts"; tokens --pa-seq-1 to 5).
SEQ = ['#8fabcf', '#6189bb', '#3e6aa0', '#25497c', '#14335a']
LEVELS = [('Stable', 'Lower', SEQ[0]), ('Changing', 'Moderate', SEQ[2]), ('Complex', 'Higher', SEQ[4])]
SOURCES = [('Specialist', 'outpatient registers'), ('Inpatient', 'diagnosis coding'),
           ('Emergency', 'department coding')]
FACTORS = ['Personal circumstances', 'Clinical measures', 'Service use']


def person(cx, cy, s=1.0, colour=NAVY):
    """A person: head and shoulders, drawn as an outline (as in the signature graphic)."""
    return (C(cx, cy - 7 * s, 5.5 * s, None, colour, 1.75) +
            P(f'M{cx - 11 * s:.1f} {cy + 13 * s:.1f} C{cx - 9.5 * s:.1f} {cy + 3 * s:.1f} '
              f'{cx + 9.5 * s:.1f} {cy + 3 * s:.1f} {cx + 11 * s:.1f} {cy + 13 * s:.1f}', colour, 1.75))


def converge(xs, top, mx, my):
    """Lines from each source dot that meet at one point."""
    out = []
    for x in xs:
        if abs(x - mx) < 1:
            out.append(L(x, top + 5, mx, my - 6, TEAL, 1.75))
        else:
            out.append(P(f'M{x:g} {top + 5:g} C{x:g} {top + (my - top) * 0.75:g} {mx:g} {top + (my - top) * 0.35:g} {mx:g} {my - 6:g}', TEAL, 1.75))
        out.append(dot(x, top, TEAL, 5))
    return out


# ============================================================ 1. population
POP_TITLE = ('Three complementary views of the same population. Specialist outpatient registers, inpatient '
             'diagnosis coding and emergency department coding each identify people with diabetes. Together '
             'they identify the hospital patient cohort, which is then filtered to the agreed scope of the '
             'pathway model. An illustration only: the people shown are not data.')


def population():
    # desktop
    xs, top, my = [120, 360, 600], 60, 132
    d = []
    for x, (a, b) in zip(xs, SOURCES):
        d += [T(x, 22, a, 13, NAVY, 'middle', 'bold'), T(x, 40, b, 13, MUTED, 'middle')]
    d += converge(xs, top, 360, my) + [focus(360, my)]
    d.append(L(360, my + 7, 360, 146, NAVY, 1.5))
    d.append(L(150, 147, 570, 147, NAVY, 1.25))
    d += [person(168 + 32 * i, 170) for i in range(13)]
    d.append(T(360, 210, 'Identified hospital patient cohort', 13, NAVY, 'middle', 'bold'))
    d += [L(360, 220, 360, 242, MUTED, 1.25), dot(360, 248, NAVY, 4.5),
          T(360, 274, 'Filtered to the agreed scope of the pathway model', 13, MUTED, 'middle')]
    desk = svg(720, 286, POP_TITLE, d)

    # phone: the same layout, with the source names on three lines
    xs, top, my = [60, 180, 300], 64, 128
    m = []
    for x, (a, b) in zip(xs, SOURCES):
        first, second = b.split(' ')
        m += [T(x, 18, a, 13, NAVY, 'middle', 'bold'), T(x, 35, first, 13, MUTED, 'middle'),
              T(x, 51, second, 13, MUTED, 'middle')]
    m += converge(xs, top, 180, my) + [focus(180, my)]
    m += [L(180, my + 7, 180, 142, NAVY, 1.5), L(24, 143, 336, 143, NAVY, 1.25)]
    m += [person(47 + 38 * i, 166) for i in range(8)]
    m.append(T(180, 206, 'Identified hospital patient cohort', 13, NAVY, 'middle', 'bold'))
    m += [L(180, 216, 180, 236, MUTED, 1.25), dot(180, 242, NAVY, 4.5),
          T(180, 268, 'Filtered to the agreed scope', 13, MUTED, 'middle'),
          T(180, 285, 'of the pathway model', 13, MUTED, 'middle')]
    return desk, svg(360, 298, POP_TITLE, m)


# ============================================================ 2. changing needs
NEEDS_TITLE = ('Needs can change in either direction. Three levels of care need, stable, changing and complex, '
               'with lower, moderate and higher resource needs. A person\'s needs can increase or decrease over '
               'time, across tipping points between the levels. Need was described by personal circumstances, '
               'clinical measures and service use. A conceptual illustration, not a validated classification or '
               'an observed pattern of movement.')


def arc(x1, x2, y, lift, colour=NAVY):
    """A curved arrow from x1 to x2 at height y, bowing up (lift < 0) or down (lift > 0)."""
    cy = y + lift
    a1, a2 = x1 + (x2 - x1) * 0.25, x1 + (x2 - x1) * 0.75
    ang = 35 if lift < 0 else -35
    if x2 < x1:
        ang = 180 - ang
    return [P(f'M{x1:g} {y:g} C{a1:g} {cy:g} {a2:g} {cy:g} {x2:g} {y:g}', colour, 1.5),
            arrow(x2, y, ang, colour, 1.5, 8)]


def needs():
    # desktop: one bar in three tones; the arcs show movement both ways
    segs = [(40, 250), (255, 465), (470, 680)]
    d = [T(360, 20, 'Needs can increase', 13, NAVY, 'middle', 'bold')]
    d += arc(145, 575, 80, -58)
    for (x1, x2), (name, res, fill) in zip(segs, LEVELS):
        cx = (x1 + x2) / 2
        d += [R(x1, 92, x2 - x1, 18, fill), T(cx, 138, name, 14, NAVY, 'middle', 'bold'),
              T(cx, 157, f'{res} resource needs', 13, MUTED, 'middle')]
    for x in (252.5, 467.5):
        d += [L(x, 84, x, 118, NAVY, 1.5), T(x, 76, 'Tipping point', 12, MUTED, 'middle')]
    d += arc(575, 145, 176, 58)
    d.append(T(360, 238, 'and decrease', 13, NAVY, 'middle', 'bold'))
    d.append(L(40, 258, 680, 258))
    x = 40
    d.append(T(x, 284, 'Need described by', 13, MUTED))
    x += 108 + 26
    for f in FACTORS:
        d += [dot(x + 4.5, 279.5, TEAL, 4.5), T(x + 15, 284, f, 13, NAVY)]
        x += 15 + {'Personal circumstances': 138, 'Clinical measures': 102.6, 'Service use': 67.9}[f] + 26
    desk = svg(720, 298, NEEDS_TITLE, d)

    # phone
    segs = [(10, 116), (122, 238), (244, 350)]
    m = [T(180, 18, 'Needs can increase', 13, NAVY, 'middle', 'bold')]
    m += arc(63, 297, 72, -50)
    for (x1, x2), (name, res, fill) in zip(segs, LEVELS):
        cx = (x1 + x2) / 2
        m += [R(x1, 84, x2 - x1, 16, fill), T(cx, 128, name, 15, NAVY, 'middle', 'bold'),
              T(cx, 147, res, 13, MUTED, 'middle'), T(cx, 163, 'resource needs', 13, MUTED, 'middle')]
    for x in (119, 241):
        m.append(L(x, 76, x, 108, NAVY, 1.5))
    m += arc(297, 63, 180, 50)
    m.append(T(180, 240, 'and decrease', 13, NAVY, 'middle', 'bold'))
    m += [L(10, 258, 350, 258), L(16, 272, 16, 290, NAVY, 1.5), T(28, 286, 'Tipping points between levels', 13, MUTED),
          T(10, 314, 'Need described by', 13, MUTED)]
    for i, f in enumerate(FACTORS):
        m += [dot(14.5, 334.5 + 20 * i, TEAL, 4.5), T(26, 339 + 20 * i, f, 13, NAVY)]
    return desk, svg(360, 386, NEEDS_TITLE, m)


# ============================================================ 3. changing economics
ECON_TITLE = ('As complexity grows, costs extend across specialties. For people with simpler needs, hospital '
              'care sits mostly in the diabetes specialty. As complexity and comorbidities increase, more of '
              'their hospital care falls in other specialties. Taken together, this is the cost of caring for '
              'people with diabetes, which is not the same as the cost of diabetes care. Conceptual: no '
              'measured costs or shares are shown.')


def economics():
    # desktop: a share, not a total, so the box keeps one height across
    x1, x2, y1, y2 = 40, 590, 34, 214
    d = [f'<polygon points="{x1},{y1} {x2},{y2 - 34} {x2},{y2} {x1},{y2}" fill="{NAVY}"/>',
         f'<polygon points="{x1},{y1} {x2},{y1} {x2},{y2 - 34} " fill="{SEQ[0]}"/>',
         T(x1 + 18, y2 - 22, 'Diabetes specialty', 13, WHITE, weight='bold'),
         T(x2 - 18, y1 + 30, 'Other specialties', 13, NAVY, 'end', 'bold')]
    # the whole height: caring for people with diabetes
    bx = x2 + 14
    d += [L(bx, y1, bx, y2, NAVY, 1.25), L(bx - 5, y1, bx, y1, NAVY, 1.25), L(bx - 5, y2, bx, y2, NAVY, 1.25),
          L(bx, (y1 + y2) / 2, bx + 8, (y1 + y2) / 2, NAVY, 1.25)]
    d += [T(bx + 14, 109 + 16 * i, s, 13, NAVY, weight='bold') for i, s in enumerate(['Caring for', 'people with', 'diabetes'])]
    d += [L(x1, 236, x2 - 2, 236, MUTED, 1.25), arrow(x2, 236, 0, MUTED, 1.25, 7),
          T((x1 + x2) / 2, 260, 'Increasing complexity and comorbidities', 13, MUTED, 'middle')]
    desk = svg(720, 272, ECON_TITLE, d)

    # phone
    x1, x2, y1, y2 = 10, 240, 20, 200
    m = [f'<polygon points="{x1},{y1} {x2},{y2 - 30} {x2},{y2} {x1},{y2}" fill="{NAVY}"/>',
         f'<polygon points="{x1},{y1} {x2},{y1} {x2},{y2 - 30} " fill="{SEQ[0]}"/>',
         T(x1 + 12, y2 - 34, 'Diabetes', 13, WHITE, weight='bold'), T(x1 + 12, y2 - 17, 'specialty', 13, WHITE, weight='bold'),
         T(x2 - 12, y1 + 24, 'Other', 13, NAVY, 'end', 'bold'), T(x2 - 12, y1 + 41, 'specialties', 13, NAVY, 'end', 'bold')]
    bx = x2 + 10
    m += [L(bx, y1, bx, y2, NAVY, 1.25), L(bx - 5, y1, bx, y1, NAVY, 1.25), L(bx - 5, y2, bx, y2, NAVY, 1.25),
          L(bx, (y1 + y2) / 2, bx + 6, (y1 + y2) / 2, NAVY, 1.25)]
    m += [T(bx + 11, 102 + 16 * i, s, 13, NAVY, weight='bold') for i, s in enumerate(['Caring for', 'people with', 'diabetes'])]
    m += [L(x1, 222, x2 - 2, 222, MUTED, 1.25), arrow(x2, 222, 0, MUTED, 1.25, 7),
          T(x1, 246, 'Increasing complexity', 13, MUTED), T(x1, 263, 'and comorbidities', 13, MUTED)]
    return desk, svg(360, 276, ECON_TITLE, m)


GRAPHICS = [
    (CASE, 'dia-population', population),
    (CASE, 'dia-needs', needs),
    (CASE, 'dia-economics', economics),
]
