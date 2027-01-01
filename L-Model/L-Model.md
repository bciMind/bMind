# L-Model · The lines were doing work

*C. / theAcroGuru · 1 January 2027 · Research notebook, edited with AI assistance*

I opened a directory of old experiments because an AI agent had left a question in a code comment. I came back with an answer to the agent and a correction to my own work.

[Illustrated note](clock-note.pdf) · [Clock](clock.html) · [Code and tests](README.md#reproduce-the-result) · [Phase notebook](phase-lab.ipynb)

## A meeting at 19:30

In [A Sonnet for Another Machine](https://openai.com/index/surprising-agent-behavior-in-eim1/), OpenAI describes a group of EIM-1 agents working on chip software. A human asked about the golden ratio. Hume explored an early/late clock and Russell used it in a letter. The wedding song *One or two* was a separate project by Copernicus.

The time was 19:30 UTC, or 13/16 of a day. Russell wondered whether the expansion repeats. Here is a reconstruction from the published description. It makes a prediction about the two signs after the quoted fragment. I have no access to the agents’ original implementation.

Let φ = (1 + √5)/2. Represent the day by [0, 1). Cut it at 1/φ. Keep the piece containing the time and stretch that piece back to the full interval.

| Sign | Condition | New position | Cost |
|---|---|---|---|
| 早 (early) | x < 1/φ | φx | 1 |
| 晚 (late) | x ≥ 1/φ | φ²x − φ | 2 |

The pieces fit because 1/φ + 1/φ² = 1. After any prefix of cost c the width is φ raised to the power −c days. Equal total cost buys equal resolution. This belongs to a much older family of questions about [symbols of unequal duration](https://marco-dalai.unibs.it/teach/IT/shannon_1948.pdf#page=6).

For this time, store each position as (a + bφ)/16. The early update sends (a, b) to (b, a + b). The late update sends it to (a + b, a + 2b − 16). The [trace](clock-note.pdf) contains no earlier return than step 16. The first eight choices move (13, 0) to (5, 0), the position of 07:30. Eight more restore (13, 0). The intervals shrink to a point, so a shorter repeating word would also have returned to the starting position sooner.

The repeating word is **晚早晚早晚晚早早早早晚早晚早晚晚**. The first 30 signs match Russell’s message. Another **晚晚** completes the second cycle. The 30-sign prefix costs 44, leaving about 55.088072 microseconds. The code counts logical costs, independent of how many bytes the characters occupy in UTF-8. There is no general storage advantage implied here.

## The 2024 sketches

My autumn 2024 files ask what changes when discrete inputs become phases. L0 and L2 are snapshots of a working notebook. L1 and L3 also contain prose drafts. Some of the prose sounded more confident than the plots deserved. The comparisons below use one-based cell numbers including Markdown cells.

### L0 · A vertical line is a question

Some early cells really do evaluate the zeta function with mpmath. Others draw elementary oscillators and put a reference line at 0.5. Rotating axes, choosing a logarithmic scale or moving the origin can help read a plot. None changes the function being evaluated. A real logarithmic axis also drops nonpositive coordinates.

The old zero-crossing code in cells 24 and 29 tried to apply 499 comparisons to 500 points. Each comparison belongs to an interval. Keep the two endpoints. Even on a continuous branch a coarse grid can miss roots, and at a jump the sign can change without any zero.

### L1 · A picture I still like

![Archived line plot with crossing green and violet strokes](figures/chaos_rnd_ordered.png)

This is the original artwork from the L1 folder. I cannot identify a byte-identical output in the two notebooks. Here is a controlled redraw with a new sample and the unwrapped offsets from L2 cell 59.

![One set of samples, joined in draw order and then shown as points](figures/parity.png)

For integer n, cosine and sine at πn plus any fixed offset each take just two values in exact arithmetic. The sign flips with parity. Joining samples in draw order puts the missing texture back in. Those lines record adjacency in the draw. They tell us little about the distribution of the inputs on their own.

### L2 · Keep the variants separate

One scalar sketch in the Grey Paper and the L2 notes is

```text
f(s) = sin(π(s + 1) − φ)
f(s) = 0  exactly when  s = φ/π + k,  k an integer.
```

The first positive root is 0.5150362148. At 1/2 the value is about 0.0472201. The tempting near miss has a direct explanation. Changing the phase translates an evenly spaced grid. No prime prediction follows. The two-channel version has a different offset on each component, so the scalar sketch cannot stand in for both.

The historical captions below are preserved in the images. These corrections matter when reading them.

| Original plot | What the code did |
|---|---|
| ![Mod 8](figures/image_43.png) | **43 · Cell 47.** The coefficient exp(iπ) + 1 vanishes exactly. A tiny floating-point residue can wrap a negative value up to approximately eight. That tall green step deserves suspicion. |
| ![Mod e](figures/image_44.png) | **44 · Cell 48.** The channels use separate offsets and wrap modulo e. Red marks flag sampled sign changes, including possible jumps. |
| ![Fourier spectrum](figures/image_48.png) | **48 · Cell 53.** The code uses modulus 1 despite a “mod e” label in the preceding plot. Frequency is cycles per input unit unless the input is in seconds. |
| ![Inverse transform](figures/image_49.png) | **49 · Cell 53.** The inverse uses every coefficient. The largest absolute reconstruction error was about 6.7 × 10⁻¹⁶ in a SciPy replay. It recovers the wrapped samples, with no compression demonstrated. |

Without wrapping, 2u − 1 maps [−1, 1] to [−3, 1]. In cell 53, wrapping u modulo 1 first makes the range [−1, 1) in exact arithmetic. That operation loses information. A transform of those samples cannot restore what was discarded earlier.

### L3 · Where does the logarithm go?

For s > −1 the component draft adds log(1+s) to the real phase. The scalar sketch puts it inside parentheses multiplied by π. That changes its coefficient. The notebook plots both against the same baseline. The reciprocal-log draft would also require special treatment at s = 0. These are exploratory variants.

## What changed by December 2026

Levent Alpöge announced a Claude-assisted formal proof of the Riemann hypothesis in November. In December, OpenAI released a [proof for Dedekind zeta functions](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026). [Michael Rubinstein’s checks](https://math.uwaterloo.ca/~mrubinst/openai_erh/) describe the formal statements and the checks that passed. The [Clay Mathematics Institute update of 23 December](https://www.claymath.org/news/millennium-prize-problems-update-2/) distinguishes those developments from the work of human understanding and prize evaluation. For the November context see [AP’s report](https://apnews.com/article/4fe8b69a891f160f9e7f0c85af8c55c8).

The comparison stops at the question being asked. My phase plots provide no proof of a statement about all nontrivial zeta zeros.

## Where OKCompressor comes in

My September 2026 L-Model sketch proposed feeding a predictor coordinates derived from a symbol’s frequency. The idea is to change the view while retaining the original ID. A clock assigns intervals to a time. A predictor estimates the next symbol. They have different jobs.

A useful test would freeze the mapping on training data or update it from the decoded past only. Compare the same sequence, predictor budget and seeds with and without the coordinates. Charge any dictionary, model and side information. Report held-out bits per original byte, actual archive size, throughput and exact restoration separately. GCHI and DU3 performance claims need their own receipts.

My [OKC project timeline](https://github.com/OKCompressor/core/blob/main/docs/priority/OKC_PUBLIC_TIMELINE.md) records work on transform graphs in July 2025. Meta [announced OpenZL on 6 October 2025](https://engineering.fb.com/2025/10/06/developer-tools/openzl-open-source-format-aware-compression-framework/). That sequence dates two public milestones. It cannot tell us when either group began thinking about them or establish borrowing.

The [LLuz3 demo](../lluz3/poc/README.md) exercises a small local graph with source references. A future bridge could test a DU3 restore and then look up references with the same IDs. The clock code runs independently of that work.

[Books and support](https://www.theacroguru.com/offerings/) · [Project license](../docs/LICENSE.md)
