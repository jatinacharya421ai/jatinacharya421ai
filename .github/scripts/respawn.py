"""Make cells eaten by the snk snake grow back shortly after being eaten.

snk animates each cell as: @keyframes X{A%{fill:C}B%,100%{fill:var(--ce)}}
(coloured until A%, empty from B% to the end of the loop). This rewrites it to
turn empty at B% and regain colour C RESPAWN_MS later.

snk also draws a progress bar under the grid that fills as cells are eaten.
With cells growing back the bar no longer matches the grid, so it is removed
and the picture is cropped to the grid.

Fails if snk's output format changes, rather than leaving some cells eaten
for good.

Usage: python respawn.py file.svg [file.svg ...]
"""
import re
import sys

RESPAWN_MS = 1500

CELL = re.compile(
    r"@keyframes (\w+)\{([\d.]+)%\{fill:(var\(--c\d\))\}([\d.]+)%,100%\{fill:var\(--ce\)\}\}"
)
CELL_KEYFRAMES = re.compile(r"@keyframes c\w*\{")
BAR = re.compile(r'<rect class="u [^>]*/>')
VIEWBOX = re.compile(r'viewBox="(-?[\d.]+) (-?[\d.]+) ([\d.]+) ([\d.]+)" width="([\d.]+)" height="([\d.]+)"')
BAR_HEIGHT = 32  # the bar sits 16px below the grid and is 12px tall


def fmt(p):
    return f"{p:.3f}".rstrip("0").rstrip(".")


def patch(svg):
    duration = int(re.search(r"animation:none (\d+)ms", svg).group(1))
    gap = RESPAWN_MS / duration * 100

    def repl(m):
        name, a, color, b = m.group(1), m.group(2), m.group(3), float(m.group(4))
        back = b + gap
        if back >= 99.98:
            return m.group(0)  # loop restarts with the cell coloured anyway
        return (
            f"@keyframes {name}{{{a}%{{fill:{color}}}"
            f"{fmt(b)}%,{fmt(back)}%{{fill:var(--ce)}}"
            f"{fmt(back + 0.02)}%,100%{{fill:{color}}}}}"
        )

    expected = len(CELL_KEYFRAMES.findall(svg))
    svg, cells = CELL.subn(repl, svg)
    if cells != expected:
        sys.exit(f"snk format changed: matched {cells} of {expected} cell animations")

    svg, bars = BAR.subn("", svg)
    if bars:
        def crop(m):
            x, y, w, h, width, height = m.groups()
            return (
                f'viewBox="{x} {y} {w} {float(h) - BAR_HEIGHT:g}" '
                f'width="{width}" height="{float(height) - BAR_HEIGHT:g}"'
            )

        svg, n = VIEWBOX.subn(crop, svg, count=1)
        if n != 1:
            sys.exit("snk format changed: could not crop the progress bar")
    return svg, cells, bars


for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        svg, cells, bars = patch(f.read())
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"{path}: {cells} cells now respawn after {RESPAWN_MS} ms, {bars} progress bar pieces removed")
