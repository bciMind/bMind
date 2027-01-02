# bMind

![Lulu · Bibliotheca](assets/lulu-bibliotheca-q13.jpg)

[License · Luna Non-Commons License v1.2](LICENSE.md)

## LLuz3 graph-query POC

LLuz3 runs three local MeTTa queries over 19 source-linked graph records. The observed result includes the Q224055 / P1269 match and source `wd-Q224055`, pinned revision `2581820456`, and four Wikipedia disambiguation links.

This demonstrates local graph retrieval and source tracking. It does not infer concepts from arbitrary text or independently verify the claims.

Run from the repository root: `python3 -m unittest discover -s lluz3/tests -v` and `./lluz3/poc/run_metta.sh`.

Next: test selected inputs through OKCompressor DU3, verify exact restoration, then follow graph links while retaining source IDs. Nereids and LLM integration remain future work.

## L-Model · phase notes and clock

A selected release of the L-Model work: phase experiments, a small early/late clock model, and a local notebook. The clock is an experimental encoding; it does not establish a connection to the Riemann hypothesis.

- [Overview](L-Model/README.md)
- [Research note](L-Model/L-Model.md)
- [Clock implementation](L-Model/clock.html)
- [Illustrated note (PDF)](L-Model/clock-note.pdf)
- [Phase notebook](L-Model/phase-lab.ipynb)

## L-Model

[![L-Model · early/late clock](L-Model/figures/clock.png)](L-Model/README.md)

[Open the L-Model notes, clock and notebook →](L-Model/README.md)

## L-Model · phase studies

<p align="center">
  <a href="L-Model/README.md"><img src="L-Model/figures/chaos_rnd_ordered.png" alt="Woven phase plot" width="32%"></a>
  <a href="L-Model/README.md"><img src="L-Model/figures/parity.png" alt="Parity plot" width="32%"></a>
  <a href="L-Model/README.md"><img src="L-Model/figures/clock.png" alt="Early and late clock" width="32%"></a>
</p>

[Notes, clock and notebook →](L-Model/README.md)

## xSynth · generative art

![xSynth 001 · Early / Late](L-Model/xSynth/weave.png)

[xSynth 001](L-Model/xSynth/README.md) turns text and prime-modulated phases into a reproducible image. The generator and manifest record the parameters and checksums.

Future exploration may connect this artistic work with steganography and OKCompressor. Those integrations are research ideas and have not yet been implemented.

## Veneciana · xSynth

[![Veneciana](L-Model/xSynth/Veneciana/Veneciana-mini.gif)](L-Model/xSynth/Veneciana/)

A generative flower synthesizer with programmable seeds, adjustable
petals, continuous audio playback and MIDI export.

[Gallery](L-Model/xSynth/Veneciana/) ·
[Download the interactive synthesizer](https://raw.githubusercontent.com/bciMind/bMind/main/L-Model/xSynth/Veneciana/index.html)

Save the HTML locally, open it and click the flower to start the music.

🎹 [Venecian Moon · Original MIDI sample](L-Model/xSynth/Veneciana/venecian-moon.mid)

## Moonshine · Phobos BY3

[Explore the byte predictor](Moonshine/Phobos-BY3/) · 199,160 parameters, a 1,833-byte receptive field and a local Rust/Burn training example.
