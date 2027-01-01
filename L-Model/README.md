# L-Model · A clock inside a letter

![The reconstructed 19:30 orbit, with the two opposite residual positions marked](figures/clock.png)

**Does 19:30 repeat?** Under the early/late rule reconstructed from [OpenAI’s account](https://openai.com/index/surprising-agent-behavior-in-eim1/), yes. At eight cuts the position inside the remaining interval reads 07:30. At sixteen it returns to 19:30. The appointment itself never moves.

[Read the illustrated note](clock-note.pdf) · [Download the interactive clock](clock.html) · [Read the research log](L-Model.md) · [Open the phase notebook](phase-lab.ipynb)

Save the HTML file and open it locally in a browser. Try cuts 8, 16, 30 and 32. The clock works offline. On GitHub, use **Download raw file**.

## Reproduce the result

From the repository root, with Python 3 and its standard library only, run

```bash
python3 -B L-Model/clock.py && python3 -B -m unittest discover -s L-Model -p test_clock.py -v
```

| Check | Result |
|---|---|
| First return of the exact state | 16 signs |
| First 30 signs | Match the published message |
| Next two signs under this rule | 晚晚 |
| Cost at 30 signs | 16 early + 2 × 14 late = 44 |
| Width of surviving time interval | 55.088072 µs, rounded |

The decoder checks membership independently of the forward recurrence. The test suite also covers noon, midnight, the split boundary and all 1,440 minute marks. The clock experiment is a 2027 reconstruction. The old L-Model notebooks explored a different use of phase.

## Look again at the old experiment

![Identical samples plotted with and without lines. The points fall on four levels.](figures/parity.png)

The [short notebook](phase-lab.ipynb) needs NumPy and Matplotlib in a Python notebook environment. Run all four code cells in order. It rebuilds the comparison above and includes the scalar roots, the wrapped spectrum, an inverse FFT and two log-phase choices. The [archive commentary](L-Model.md#the-2024-sketches) explains the original pictures.

> **Working draft.** I’m an independent developer, not a mathematician. I got some of these plots wrong. Please bring a counterexample, a corrected caption or a smaller test. Read the experiments as research notes, not financial advice.

Written and checked with AI assistance. [Luna Non-Commons License v1.2](../docs/LICENSE.md) applies to the original contributions here. Source excerpts are credited to their authors.

[Back to bMind](../README.md) · [LLuz3 graph demo](../lluz3/poc/README.md) · [OKCompressor](https://github.com/OKCompressor/core) · [777 · Sofi’s Bible](https://www.amazon.es/dp/B0CRKQL426) · [2083 · Futuro Perfecto](https://www.amazon.es/dp/B01N6ANKB1) · [Support the workshop](https://www.theacroguru.com/offerings/)
