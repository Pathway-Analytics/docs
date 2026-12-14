"""Case studies index thumbnails, drawn from each case study's own figures.

Writes page-ready SVGs (colours by class, so dark mode follows the site) plus
light and dark PNG previews for review. No text inside the drawings.

Needs Python 3 and rsvg-convert. Run it outside the browser session:
    python3 infra/graphics/make_thumbs.py --out /tmp/cs-thumbs
It writes only to the --out folder (default: a temporary folder outside the
repo), so running it never leaves SVGs or PNGs in the repository. Paste the
SVGs inline into case-studies/README.md; never commit the PNGs.
"""
import argparse
import os
import subprocess
import tempfile

# Class -> (light, dark), used only for the review PNGs. These hex values mirror
# the --pa-* tokens in assets/css/custom.css and must be kept in step with them.
# On the site the colours come from cs-thumbs.css, which uses the tokens.
COLOURS = {
    'th-panel':  ('#f4f6f8', '#172033'),   # --pa-surface-sunken / --pa-surface-raised (dark)
    'th-navy':   ('#14335a', '#9db8dd'),   # --pa-navy / --pa-navy-text (dark)
    'th-teal':   ('#518386', '#518386'),   # --pa-teal
    'th-gold':   ('#c9a24a', '#c9a24a'),   # --pa-gold
    'th-rule':   ('#c4cad1', '#4b5563'),   # --pa-border-strong
    'th-dot':    ('#5f6b7a', '#94a3b8'),   # --pa-text-subtle
    'th-band-1': ('#8fabcf', '#3e6aa0'),   # light: --pa-seq-1, dark: --pa-seq-3
    'th-band-2': ('#3e6aa0', '#6189bb'),   # light: --pa-seq-3, dark: --pa-seq-2
    'th-band-3': ('#14335a', '#9db8dd'),   # light: --pa-navy, dark: --pa-navy-text
}

HEAD = ('<svg class="cs-thumb" viewBox="0 0 360 200" xmlns="http://www.w3.org/2000/svg" '
        'aria-hidden="true" focusable="false">'
        '<rect class="th-panel f" width="360" height="200"/>')


def tariff():
    # "From care to payment": two data streams merge, cross from provider to
    # Grouper (dashed rule), and become the gold charging stage.
    return HEAD + ''.join([
        '<path class="th-navy s" d="M30 84 H118 Q132 84 140 100" stroke-width="2.5" stroke-linecap="round"/>',
        '<path class="th-teal s" d="M30 116 H118 Q132 116 140 100" stroke-width="2.5" stroke-linecap="round"/>',
        '<circle class="th-navy f" cx="70" cy="84" r="5"/>',
        '<circle class="th-teal f" cx="96" cy="116" r="5"/>',
        '<line class="th-navy s" x1="140" y1="100" x2="190" y2="100" stroke-width="2.5"/>',
        '<line class="th-rule s" x1="198" y1="52" x2="198" y2="148" stroke-width="1.5" stroke-dasharray="4 5"/>',
        '<line class="th-gold s" x1="206" y1="100" x2="330" y2="100" stroke-width="2.5" stroke-linecap="round"/>',
        '<circle class="th-gold f" cx="236" cy="100" r="5.5"/>',
        '<circle class="th-gold f" cx="294" cy="100" r="5.5"/>',
    ]) + '</svg>\n'


def sexual_assault():
    # "Who pays": steps along the victim's pathway gather into one total cost
    # (gold), which is shared between six public bodies.
    p = ['<line class="th-navy s" x1="40" y1="52" x2="320" y2="52" stroke-width="2"/>']
    for i in range(8):
        x = 40 + i * 40
        p.append(f'<circle class="th-teal f" cx="{x}" cy="52" r="4.5"/>')
        p.append(f'<line class="th-rule s" x1="{x}" y1="60" x2="{x}" y2="76" stroke-width="1.5"/>')
    p += ['<line class="th-rule s" x1="40" y1="76" x2="320" y2="76" stroke-width="1.5"/>',
          '<line class="th-rule s" x1="180" y1="76" x2="180" y2="101" stroke-width="1.5"/>',
          '<circle class="th-gold f" cx="180" cy="108" r="6.5"/>',
          '<line class="th-navy s" x1="180" y1="115" x2="180" y2="136" stroke-width="1.5"/>',
          '<line class="th-navy s" x1="55" y1="136" x2="305" y2="136" stroke-width="1.5"/>']
    for i in range(6):
        x = 55 + i * 50
        p.append(f'<line class="th-navy s" x1="{x}" y1="136" x2="{x}" y2="152" stroke-width="1.5"/>')
        p.append(f'<circle class="th-navy f" cx="{x}" cy="156" r="4.5"/>')
    return HEAD + ''.join(p) + '</svg>\n'


def diabetes(arrows=True):
    # "Levels of need": stable, changing, complex as equal bands (equal widths
    # on purpose: no implied shares), with needs moving up and down.
    p = ['<path class="th-navy s" d="M90 82 Q180 36 270 82" stroke-width="2" stroke-linecap="round"/>',
         '<rect class="th-band-1 f" x="40" y="92" width="88" height="16"/>',
         '<rect class="th-band-2 f" x="136" y="92" width="88" height="16"/>',
         '<rect class="th-band-3 f" x="232" y="92" width="88" height="16"/>',
         '<line class="th-navy s" x1="132" y1="84" x2="132" y2="116" stroke-width="1.2"/>',
         '<line class="th-navy s" x1="228" y1="84" x2="228" y2="116" stroke-width="1.2"/>',
         '<path class="th-navy s" d="M270 118 Q180 164 90 118" stroke-width="2" stroke-linecap="round"/>']
    if arrows:
        p += ['<path class="th-navy s" d="M262 76 L270 82 L260 85" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
              '<path class="th-navy s" d="M98 115 L90 118 L99 124" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>']
    return HEAD + ''.join(p) + '</svg>\n'


# Fast-Track Cities funding gaps: rows are parts of the HIV pathway, columns are
# funders (local authorities, NHS England specialised, justice health, CCGs,
# Public Health England, other). Pattern copied from ftc-funding-gaps.svg.
FTC_ROWS = [
    [[0, 4], [1], ('gap', [5]), [0, 1], [1, 2]],
    [[0], [0, 1], ('gap', [1, 5]), [2], [3], [1]],
    [[1], ('gap', [0, 1, 3, 5]), [2, 5], [1, 3, 5], ('gap', [0, 5]), [1, 3, 5], ('gap', [0, 1, 5])],
]


def ftc_gaps():
    # "Asset and gap": who funds each part of the HIV pathway (one faint column
    # per funder), with the five parts where funding was unclear or absent
    # marked by a gold dashed line. Every row of ftc-funding-gaps is kept.
    cols = [104, 136, 168, 200, 232, 264]
    p = [f'<line class="th-rule s" x1="{x}" y1="16" x2="{x}" y2="184" stroke-width="0.8"/>' for x in cols]
    y = 22
    for group in FTC_ROWS:
        for row in group:
            gap = isinstance(row, tuple)
            funders = row[1] if gap else row
            if gap:
                p.append(f'<line class="th-gold s" x1="290" y1="{y}" x2="320" y2="{y}" stroke-width="4" stroke-dasharray="6 4"/>')
            for c in funders:
                cls = 'th-navy' if gap else 'th-dot'
                p.append(f'<circle class="{cls} f" cx="{cols[c]}" cy="{y}" r="4"/>')
            y = round(y + 8.6, 1)
        y += 9
    return HEAD + ''.join(p) + '</svg>\n'



# ---- Insights index thumbnails ----------------------------------------------

def insight_esbi():
    # "Evaluation starts before investment" (esbi-fig1-design): decisions made
    # separately (four disconnected segments) against integrated investment
    # design (pathways, funding and information drawn together before award,
    # leading to an evidence-informed decision, gold).
    p = []
    for x0 in (40, 113, 186, 259):
        p.append(f'<circle class="th-dot f" cx="{x0}" cy="58" r="4"/>')
        p.append(f'<line class="th-dot s" x1="{x0}" y1="58" x2="{x0 + 58}" y2="58" stroke-width="1.5"/>')
        p.append(f'<line class="th-dot s" x1="{x0 + 58}" y1="52" x2="{x0 + 58}" y2="64" stroke-width="1.5"/>')
    p.append('<line class="th-rule s" x1="40" y1="88" x2="320" y2="88" stroke-width="0.8"/>')
    for y in (112, 136, 160):
        p.append(f'<path class="th-teal s" d="M40 {y} H96 C122 {y} 124 136 150 136" stroke-width="2.2" stroke-linecap="round"/>')
    p += ['<line class="th-navy s" x1="150" y1="136" x2="306" y2="136" stroke-width="2.5"/>',
          '<circle class="th-navy f" cx="150" cy="136" r="5"/>',
          '<circle class="th-navy f" cx="212" cy="136" r="5"/>',
          '<circle class="th-navy f" cx="262" cy="136" r="5"/>',
          '<circle class="th-gold f" cx="314" cy="136" r="6.5"/>']
    return HEAD + ''.join(p) + '</svg>\n'


def insight_three_levels():
    # "What is health economics for?" (three-levels-rings): treating at the
    # centre, preventing around it, changing structures furthest out. Most
    # health economics works at the centre; the causes sit further out (gold).
    # Equal ring spacing on purpose: no implied sizes.
    return HEAD + ''.join([
        '<line class="th-rule s" x1="40" y1="172" x2="320" y2="172" stroke-width="1"/>',
        '<path class="th-gold s" d="M54 172 A126 126 0 0 1 306 172" stroke-width="2.5"/>',
        '<path class="th-teal s" d="M96 172 A84 84 0 0 1 264 172" stroke-width="2.2"/>',
        '<path class="th-navy f" d="M138 172 A42 42 0 0 1 222 172 Z"/>',
    ]) + '</svg>\n'


def insight_hidden_cost():
    # "The hidden cost of evidence failure" (Evidence by Design 02). Conceptual,
    # not an empirical relationship or an inevitable loss: two feasible paths
    # from a common starting point. Navy: evidence generated while it can still
    # be collected. Teal: a path with an inherited shortfall, dashed where
    # observations were never made, before the observation window (dashed
    # rule) closes. The gold interval is the decision value at stake between
    # them. No axes or values.
    return HEAD + ''.join([
        '<line class="th-rule s" x1="124" y1="40" x2="124" y2="168" stroke-width="1.2" stroke-dasharray="4 5"/>',
        '<path class="th-navy s" d="M40 104 C78 104 92 64 130 64 H290" stroke-width="2.5" stroke-linecap="round"/>',
        '<path class="th-teal s" d="M40 104 C70 104 86 132 124 140" stroke-width="2.2" stroke-dasharray="5 5" stroke-linecap="round"/>',
        '<line class="th-teal s" x1="124" y1="140" x2="290" y2="140" stroke-width="2.2" stroke-linecap="round"/>',
        '<circle class="th-navy f" cx="40" cy="104" r="5"/>',
        '<circle class="th-navy f" cx="206" cy="64" r="4.5"/>',
        '<circle class="th-navy f" cx="290" cy="64" r="5"/>',
        '<circle class="th-teal f" cx="206" cy="140" r="4.5"/>',
        '<circle class="th-teal f" cx="290" cy="140" r="5"/>',
        '<line class="th-rule s" x1="298" y1="64" x2="314" y2="64" stroke-width="1"/>',
        '<line class="th-rule s" x1="298" y1="140" x2="314" y2="140" stroke-width="1"/>',
        '<line class="th-gold s" x1="320" y1="64" x2="320" y2="140" stroke-width="2.5"/>',
        '<line class="th-gold s" x1="313" y1="64" x2="327" y2="64" stroke-width="2.5"/>',
        '<line class="th-gold s" x1="313" y1="140" x2="327" y2="140" stroke-width="2.5"/>',
    ]) + '</svg>\n'


FILES = {
    'cs-thumb-sexual-health-tariff': tariff(),
    'cs-thumb-sexual-assault-services': sexual_assault(),
    'cs-thumb-diabetes-no-arrows': diabetes(False),
    'cs-thumb-fast-track-cities-gaps': ftc_gaps(),
    'in-thumb-evaluation-starts-before-investment': insight_esbi(),
    'in-thumb-what-is-health-economics-for': insight_three_levels(),
    'in-thumb-hidden-cost-of-evidence-failure': insight_hidden_cost(),
}


def resolved(svg, mode):
    i = 0 if mode == 'light' else 1
    css = ''.join(f'.{k}.f{{fill:{v[i]}}}.{k}.s{{stroke:{v[i]};fill:none}}' for k, v in COLOURS.items())
    return svg.replace('focusable="false">', f'focusable="false"><style>{css}</style>', 1)


CSS = """/* Case studies index thumbnails (cs-thumb). Colours follow the site tokens,
   so light and dark mode need no separate files. */
.cs-thumb { width: 100%; height: auto; display: block; }
.cs-thumb .s { fill: none; }
.cs-thumb .th-panel.f { fill: var(--pa-surface-sunken); }
.cs-thumb .th-navy.f { fill: var(--pa-navy); }   .cs-thumb .th-navy.s { stroke: var(--pa-navy); }
.cs-thumb .th-teal.f { fill: var(--pa-teal); }   .cs-thumb .th-teal.s { stroke: var(--pa-teal); }
.cs-thumb .th-gold.f { fill: var(--pa-gold); }   .cs-thumb .th-gold.s { stroke: var(--pa-gold); }
.cs-thumb .th-rule.s { stroke: var(--pa-border-strong); }
.cs-thumb .th-dot.f { fill: var(--pa-text-subtle); }
.cs-thumb .th-dot.s { stroke: var(--pa-text-subtle); }
.cs-thumb .th-band-1.f { fill: var(--pa-seq-1); }
.cs-thumb .th-band-2.f { fill: var(--pa-seq-3); }
.cs-thumb .th-band-3.f { fill: var(--pa-navy); }
html[data-theme="dark"] .cs-thumb .th-panel.f { fill: var(--pa-surface-raised); }
html[data-theme="dark"] .cs-thumb .th-navy.f { fill: var(--pa-navy-text); }
html[data-theme="dark"] .cs-thumb .th-navy.s { stroke: var(--pa-navy-text); }
html[data-theme="dark"] .cs-thumb .th-band-1.f { fill: var(--pa-seq-3); }
html[data-theme="dark"] .cs-thumb .th-band-2.f { fill: var(--pa-seq-2); }
html[data-theme="dark"] .cs-thumb .th-band-3.f { fill: var(--pa-navy-text); }
"""

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--out', default=os.path.join(tempfile.gettempdir(), 'cs-thumbs'))
    ap.add_argument('--no-png', action='store_true', help='write the SVGs and CSS only')
    OUT = ap.parse_args().out
    no_png = ap.parse_args().no_png
    os.makedirs(OUT, exist_ok=True)
    for name, svg in FILES.items():
        with open(os.path.join(OUT, name + '.svg'), 'w') as f:
            f.write(svg)
        for mode in ('light', 'dark') if not no_png else ():
            tmp = os.path.join(OUT, f'.{name}-{mode}.svg')
            with open(tmp, 'w') as f:
                f.write(resolved(svg, mode))
            subprocess.run(['rsvg-convert', '-w', '720', tmp, '-o',
                            os.path.join(OUT, f'{name}-{mode}.png')], check=True)
            os.remove(tmp)
    with open(os.path.join(OUT, 'cs-thumbs.css'), 'w') as f:
        f.write(CSS)
    print('Wrote', OUT)
