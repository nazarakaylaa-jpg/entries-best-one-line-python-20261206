"""Best One Line of Python: a single line that draws the Mandelbrot set.

Writes the one-liner (185 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). The line itself, run as written, prints a
78x24 ASCII rendering of the Mandelbrot set: 40 escape-time iterations of
z = z*z + c over the complex plane, via functools.reduce.
"""

import os

ENTRY = r'''from functools import reduce;print('\n'.join(''.join('#'if abs(reduce(lambda z,_:z*z+c,range(40),0j))<2 else' 'for c in[complex(x/29-2.05,y/12-1)for x in range(78)])for y in range(25)))'''

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
