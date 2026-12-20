# LateExcuse Pro — One Line: The Funniest Excuse for Being Late to Work

![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)
![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/shubings/makefun-late-work-excuse-20261220/rank.svg)
![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/shubings/makefun-late-work-excuse-20261220/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

A deterministic, standard-library-only Python entry that writes a single
one-line excuse for being late to work (at most 160 characters) to
`entry.txt`. The line is framed as a punchy app-store style pitch for an
excuse-generator app, with the sample excuse carrying the joke: an
elevator that stopped so a wedding party could practise.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
