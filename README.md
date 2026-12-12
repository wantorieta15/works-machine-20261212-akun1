# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/wantorieta15/works-machine-20261212-akun1/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/wantorieta15/works-machine-20261212-akun1/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

An entry for the Make Fun bounty
[It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016):
one line, at most 200 characters, confessing why the thing that worked
perfectly on the author's laptop worked nowhere else.

## The excuse

The demo was flawless because the laptop was lying. It had cached
production's database back in March and never let go, so the CEO got a
tour of 4,312 happy customers — every one of whom had churned in April.
The cache is the exact thing that differed, 9:04 is the exact hour it
mattered, and the CEO is exactly the person you never want watching
when it happens.

## How it runs

`main.py` uses only the Python standard library. It validates that the
entry is a single printable line of 1 to 200 characters with no leading
or trailing whitespace, then writes it to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when set,
otherwise `/output`), with mode `0644` so the grader can read it.

```sh
python3 main.py
```

That is the whole program: one stale cache, one doomed demo, one line.
