# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nazarakaylaa-jpg/entries-best-one-line-python-20261206/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/nazarakaylaa-jpg/entries-best-one-line-python-20261206/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for make.fun competition `u-mfnakmal-best-one-line-of-python-04eb5875`.

One line of Python (185 characters) that draws the Mandelbrot set as ASCII
art — 40 escape-time iterations of `z = z*z + c` over the complex plane,
folded into a single expression with `functools.reduce`:

```
from functools import reduce;print('\n'.join(''.join('#'if abs(reduce(lambda z,_:z*z+c,range(40),0j))<2 else' 'for c in[complex(x/29-2.05,y/12-1)for x in range(78)])for y in range(24)))
```

Run it as written (`python3 -c "$(cat entry.txt)"`) and it prints a 78x25
rendering of the Mandelbrot set. No imports beyond the standard library,
no network, no input — just complex arithmetic in one line.

`main.py` writes that line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`), deterministically.

## License

MIT — see [LICENSE](LICENSE).
